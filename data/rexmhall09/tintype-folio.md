# rexmhall09/tintype-folio

## Resumen

Tintype Folio es un modelo de difusion de texto enmascarada (masked diffusion) de 1.031,3 millones de parametros, desarrollado por rexmhall09 y publicado bajo licencia Apache-2.0. A diferencia de los transformers autorregresivos clasicos, no genera token a token de izquierda a derecha: desarrolla pasajes completos en paralelo mediante oleadas de difusion (denoising), lo que permite fijar palabras, rellenar huecos y reescribir fragmentos preservando el contexto en ambos lados.

Es el modelo insignia de la familia Tintype, que incluye Pocket (150M) y Portrait (396M). La arquitectura es un transformer de difusion bidireccional nativo con RoPE y activaciones GeGLU: 28 capas, 28 cabezas, d_model de 1792 y d_ff de 3840. Su ventana de contexto es de 256 tokens y el vocabulario es de 50.368 tokens con tokenizador Byte-Level BPE propio, con tokens especiales [MASK] (50284), [CLS] (50281) y [SEP] (50282).

Es relevante ahora por dos motivos: por un lado, explora un paradigma alternativo a la generacion auto-regresiva para escritura creativa e infilling; por otro, se integra con un paquete Python propio (`tintype`) y una interfaz web local que se ejecuta en el navegador sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Native Bidirectional Masked Diffusion Transformer (RoPE, GeGLU) |
| Parametros totales | 1.031.314.112 (aprox. 1031.3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye en BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~2063 MB) |
| Capas / Cabezas / Ancho | 28 capas, 28 cabezas, d_model = 1792 |
| Dimension feed-forward | d_ff = 3840 (GeGLU) |
| Vocabulario | 50.368 tokens, Byte-Level BPE |
| Tokens especiales | [CLS] = 50281, [SEP] = 50282, [MASK] = 50284 |
| Tamano del repo | 2.1 GB |
| Libreria | transformers (con `trust_remote_code=True`) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue un diseno de difusion de texto enmascarada nativo: no es un transformer autorregresivo adaptado, sino un transformer bidireccional entrenado para desenmascarar simultaneamente multiples posiciones en oleadas iterativas. La arquitectura emplea RoPE (rotary positional embeddings) y activaciones GeGLU, con 28 capas, 28 cabezas y una dimension de modelo de 1792.

El mecanismo de inferencia expuesto en la API (`develop_ids`) recibe un canvas con tokens [CLS], contenido prefijado, un bloque de tokens [MASK] y contenido sufijado, y devuelve una secuencia desarrollada junto con un `wave_map` que indica en que oleada se resolvio cada token. Adicionalmente, el paquete `tintype` expone un metodo `bridge` para rellenar huecos entre dos fragmentos de texto con `gap_tokens` controlables (por ejemplo, 32 tokens).

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO, ni los pasos de denoising usados en entrenamiento. Tampoco se detalla la configuracion de schedule de ruido ni el numero de pasos disponible en inferencia mas alla del ejemplo (steps=16, temperature=0.62, top_p=0.90).

## Capacidades

- Generacion de texto en paralelo mediante difusion enmascarada (waves de denoising).
- Infilling y bridging: rellenar huecos entre un prefijo y un sufijo con control sobre `gap_tokens`.
- Edicion de spans: disolver y reescribir fragmentos manteniendo el contexto a izquierda y derecha.
- Fijado de palabras (pinning) en cualquier posicion del canvas para guiar la generacion.
- Generacion de texto en ingles (unico idioma soportado).
- Escritura creativa de pasajes completos por oleadas.
- Inferencia local con PyTorch, Apple Silicon o CUDA.
- Integracion con transformers mediante `trust_remote_code=True`.
- Uso de la interfaz web local (tintype.rexmhall.com) que se ejecuta en el navegador.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Escritura creativa asistida: el modelo puede generar un parrafo completo en paralelo desde un prefijo y un sufijo dados, lo que permite al autor fijar frases de apertura y cierre y que el modelo rellene el desarrollo intermedio con coherencia global y no solo local.
- Relleno de huecos en guiones y dialogos: mediante `bridge()` con `gap_tokens` controlable se pueden interpolar intervenciones de personajes entre dos lineas fijas, util en salas de guionistas y escritura de ficcion interactiva.
- Edicion de frases en revision editorial: dado un texto con un fragmento marcado como [MASK], el modelo reescribe ese span preservando el contexto circundante, adecuado para herramientas tipo "reescribe esta frase" en editores.
- Generacion de prompts y plantillas de texto: con 256 tokens de contexto, el modelo encaja en tareas de expansión o reformulacion de consignas breves y densas, como notas de estilo o sinopsis.
- Prototipado de investigacion en modelos de difusion de texto: al ser un transformer de difusion nativo de 1B y los pesos expuestos (`wave_map`), sirve para estudiar trayectorias de denoising, schedules y comparativas frente a modelos autorregresivos en tareas de infilling.
- Despliegue en portatil Apple Silicon: con 1.031M de parametros en BF16 (~2 GB), el modelo cabe en un portatil con GPU integrada para pruebas de escritura interactiva sin necesidad de servidor.
- Aplicaciones de escritura en navegador: la interfaz web local y la libreria `tintype` permiten integrar generacion paralela en cuadernos o editores web para sesiones de escritura colaborativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo de pesos; con estados intermedios, mapa de oleadas y overhead de CUDA, el consumo real estara por encima de 3 GB.
- En FP16/BF16 cabe en GPU consumer con 4 GB o mas, como RTX 3050 8GB, RTX 3060 12GB, RTX 4070 o superiores.
- Recomendado GPU: RTX 4090, RTX A6000, A100 40GB, H100 para iteracion rapida; tambien funcional en Apple Silicon (M1/M2/M3 con 8 GB o mas de memoria unificada).
- Cabe en consumer GPU: si, con cuantizacion no disponible; en BF16 requiere una GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch directo (transformers con `trust_remote_code=True`), el paquete `tintype` propio, y ejecucion en el navegador a traves de la demo local de tintype.rexmhall.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `steps=16` para 32 tokens de hueco; no hay numeros medidos.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Por categoria (modelos de difusion de texto enmascarada de tamano ~1B), se pueden considerar alternativas como SSM-1B y DiffusionLM de LLaDA, pero no hay datos de este modelo frente a ellas. Como referencia dentro de la propia familia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tintype Pocket | 150M | no disponible | Apache-2.0 | rexmhall09/tintype-pocket |
| Tintype Portrait | 396M | no disponible | Apache-2.0 | rexmhall09/tintype-portrait |
| Tintype Folio | 1031.3M | 256 tokens | Apache-2.0 | rexmhall09/tintype-folio |

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: insuficiente para documentos largos, historiales de conversacion extensos o tareas que requieran contexto masivo.
- Solo soporta ingles (`en`); no se declara multilingue.
- Modelo recien publicado (30/12/2026), con 0 descargas y 0 likes en el Hub y sin benchmarks publicados: el rendimiento real no esta verificado independientemente.
- El codigo remoto requiere `trust_remote_code=True`; conviene revisar `modeling_*.py` antes de ejecutar en produccion.
- No es autorregresivo; no es compatible con pipelines de transformers estandar orientadas a generacion izquierda-a-derecha, ni con `AutoModelForCausalLM` segun la documentacion.
- Riesgo de alucinacion y deriva en textos largos no cuantificado; al usar generacion paralela, no hay garantia de coherencia causal estricta.
- No se proporcionan datos de cuantizacion (GGUF, INT8, INT4), lo que limita el despliegue en entornos de baja memoria o en CPU puro.
- No se documenta soporte para tool calling, agentes, multilingue ni vision; usarlo para esos fines no esta soportado.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero al tratarse de un modelo de investigacion con 0 uso declarado, conviene hacer evaluaciones propias antes de produccion.
- El vocabulario y los tokens especiales son especificos ([CLS]=50281, [SEP]=50282, [MASK]=50284): cualquier integracion debe respetarlos.

## Enlaces

- Hugging Face: https://huggingface.co/rexmhall09/tintype-folio
- Tintype Pocket: https://huggingface.co/rexmhall09/tintype-pocket
- Tintype Portrait: https://huggingface.co/rexmhall09/tintype-portrait
- Repositorio GitHub: https://github.com/rexmhall09/tintype
- Demo web local: https://tintype.rexmhall.com
- Paper: no disponible
- Otros enlaces: no disponibles
