# Voltline/vimeml-zh-v2

## Resumen

VimeML Chinese v2 es una familia de modelos decoder-only en chino simplificado disenados especificamente para metodos de entrada por pinyin. Desarrollada por Voltline, la familia incluye tres variantes (20M, 200M y 800M parametros) que comparten un tokenizador SentencePiece de 12.288 piezas y un mismo formato de prompt. El modelo realiza tres tareas: generacion de frases completas a partir de pinyin (completo, iniciales o mixto) condicionada al contexto previo al cursor, reranking de candidatos de un metodo de entrada (librime con rime-ice en el cliente Vime) y prediccion de frases tras el cursor.

La relevancia de esta version radica en que v2 amplia las capacidades de v1 (que solo hacia reranking y prediccion) anadiendo generacion completa de frases, y en que la variante de 20M se distribuye empaquetada en Core ML con cuantizacion INT8 para ejecucion en iPhone, mientras que las variantes de 200M y 800M se distribuyen en PyTorch para escritorio. No es un modelo de instrucciones ni de chat: la tokenizacion, el diccionario de lecturas, la busqueda beam y el rescoring se ejecutan fuera de la red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tiny GPT), d_model 384, 9 capas, 6 cabezas, SwiGLU 960, RMSNorm, posiciones aprendidas, embeddings atados |
| Parametros totales | 20.036.736 (20m) / 193.625.088 (200m) / 776.524.928 (800m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | INT8 block32 (Core ML para 20m); FP32 para los pesos PyTorch |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | GPL-3.0-or-later (con excepcion para App Store) |
| Formato de pesos | PyTorch (`.pt` FP32) y Core ML `.mlpackage` (INT8 block32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura compacta tipo tiny GPT, con d_model de 384, 9 capas, 6 cabezas de atencion, SwiGLU de dimension 960, RMSNorm, posiciones aprendidas y embeddings atados. El tokenizador es SentencePiece unigram con 12.288 piezas, con tokens especiales para tareas (CTX, READ, OUT) y un token de continuacion incremental de un byte (`CONT_ID = 37`). El prompt sigue el formato `[BOS, CTX] + contexto + [READ] + teclas + [OUT]`, con hasta 64 caracteres de contexto a la izquierda.

El entrenamiento se realizo en seis etapas secuenciales: pretraining de modelo de lenguaje sobre FineWeb2 `cmn_Hani` y LCCC (844.730 actualizaciones); tareas de pinyin (60.000 actualizaciones) con pinyin completo, abreviaturas mixtas, iniciales y errores de teclado; destilacion a nivel de token desde el profesor de 200M (30.000 actualizaciones); post-entrenamiento coloquial con parrafos de FineWeb2, Douban, MMChat y Tieba (30.000 actualizaciones); reutilizacion de palabras nuevas para nombres PER/LOC/ORG (10.000 actualizaciones); y estabilizacion incremental con KL y el marcador de prefijo parcial `<CONT>` (4.000 actualizaciones). La generacion usa busqueda beam restringida (beam 16, topk 10, lambda 1.6) con autoscoring, y decodificacion deslizante incremental por consenso.

## Capacidades

- Generacion de frases completas a partir de pinyin (completo, iniciales o mixto) condicionada al contexto previo al cursor.
- Reranking de candidatos de metodos de entrada (librime con rime-ice).
- Prediccion de frases tras el cursor.
- Decodificacion incremental por pulsacion de tecla con marcador de prefijo parcial.
- Reutilizacion de nombres propios nuevos (PER/LOC/ORG) introducidos en el contexto.
- Modelado de lenguaje en chino simplificado con ventana de 128 tokens.
- No soporta tool calling, function calling, agentes ni modo thinking.
- No es un modelo de instrucciones ni de chat.

## Casos de uso

- Metodo de entrada en iPhone: la variante 20M en Core ML INT8 se integra en el cliente Vime para generacion de frases, reranking y prediccion en tiempo real con latencia baja gracias a su tamano reducido y al paquete multifuncion con KV-cache por lotes.
- Reranking de candidatos en escritorio: la variante 200M o 800M puede reordenar los candidatos de librime/rime-ice segun el contexto previo, mejorando la precision frente a un diccionario estatico.
- Prediccion de texto tras el cursor: el modelo sugiere continuaciones de frase en editores o campos de texto, aprovechando los 64 caracteres de contexto a la izquierda.
- Generacion de frases para usuarios con pinyin abreviado: soporta iniciales y abreviaturas mixtas, util para usuarios que escriben rapido con solo las iniciales.
- Correccion de errores de teclado: el modelo fue entrenado con errores de teclado junto a ventanas de LM, por lo que puede recuperar la frase intended cuando el usuario teclea mal.
- Reutilizacion de nombres propios: en conversaciones o documentos donde se introduce un nombre PER/LOC/ORG, el modelo puede reutilizarlo en la generacion posterior.
- Despliegue en dispositivos con recursos limitados: la variante 20M en INT8 block32 cabe en memoria de iPhone y permite inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `evaluation/summary.json` con resultados agregados de test, ciegos, alineacion y latencia para 20m, 200m y 800m, pero no se proporcionan cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20M en FP32 ~80 MB, en INT8 ~20 MB; 200M en FP32 ~775 MB; 800M en FP32 ~3,1 GB.
- GPU recomendadas: no disponible; el modelo es pequeno y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, todas las variantes caben en cualquier GPU consumer (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: Core ML (20m, iPhone), PyTorch con el codigo incluido en `source/` y `infer.py`; no es compatible con `AutoModel` de Transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible (los ficheros `evaluation/summary.json` contienen datos de latencia, pero no se detallan en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VimeML Chinese v2 (20m/200m/800m) | 20M / 193M / 776M | 128 tokens | Pinyin a frase, reranking, prediccion | GPL-3.0-or-later | Hugging Face, Core ML, PyTorch |
| vimeml-tiny-zh-v1 | no disponible | no disponible | Reranking y prediccion | no disponible | Hugging Face |
| Modelos de LM chino generalistas | no disponible | no disponible | Generacion de texto general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 128 tokens, con hasta 64 caracteres de contexto a la izquierda; no apto para tareas de contexto largo.
- Solo chino simplificado; no soporta otros idiomas.
- No es un modelo de instrucciones ni de chat; no soporta tool calling ni agentes.
- Riesgo de alucinacion en la generacion de frases, aunque la busqueda beam restringida y el rescoring mitigan parcialmente este riesgo.
- Licencia GPL-3.0-or-later con excepcion para App Store; el uso comercial fuera de esa excepcion requiere cumplir con GPL-3.0.
- Requiere ejecutar codigo externo para tokenizacion, diccionario de lecturas, beam search y rescoring; no hay integracion `trust_remote_code` ni `AutoModel`.
- El modelo es especifico para metodos de entrada por pinyin; su uso fuera de ese dominio no esta soportado.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Voltline/vimeml-zh-v2
- Modelo v1: https://huggingface.co/Voltline/vimeml-tiny-zh-v1
