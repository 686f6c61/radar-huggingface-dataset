# semihbceylan/SBC-Bilge-9B-Instruct-GGUF

## Resumen

SBC-Bilge-9B-Instruct-GGUF es la distribucion en formato GGUF del modelo SBC-Bilge-9B-Instruct, un ajuste fino orientado a conversacion en turco derivado de Bilge-9B-Base, el modelo base desarrollado por TÜBİTAK BİLGEM. El trabajo de ajuste y cuantizacion lo publica el usuario semihbceylan como una construccion comunitaria independiente, sin vinculacion ni respaldo oficial por parte de TÜBİTAK. El modelo resuelve el caso de uso de un asistente conversacional en turco ejecutable de forma local, sin conexion a internet, sobre llama.cpp.

La relevancia practica del artefacto esta en que empaqueta un modelo de 9.031.693.312 parametros en tres niveles de cuantizacion (Q4_K_M, Q8_0 y BF16) con el tokenizer propio de Bilge y su plantilla de chat ya embebidos en los ficheros. Esto permite desplegar un modelo de ~9B en hardware de consumo: la variante Q4_K_M ocupa 5,5 GB y requiere aproximadamente 6 GB de RAM o VRAM. El modelo incorpora un modo de razonamiento hibrido, con etiquetas think en las que el modelo razona antes de responder en preguntas dificiles, desactivable mediante un parametro de plantilla de chat.

La ficha se centra en la version GGUF, que hereda las capacidades del modelo Instruct original. No se dispone de informacion publica sobre el dataset de ajuste, el numero de tokens de entrenamiento ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-Base de TÜBİTAK BİLGEM; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (sin imatrix) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) + Acceptable Use Policy |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base, mas alla de su naturaleza de modelo de lenguaje de ~9B parametros. El proceso de construccion de esta version GGUF si esta documentado: un adaptador LoRA se fusiono con Bilge-9B-Base para producir SBC-Bilge-9B-Instruct, y posteriormente se convirtio a GGUF con `convert_hf_to_gguf.py` (en BF16) y se cuantizo con `llama-quantize` usando el commit `5303dd9c7` de llama.cpp. Las cuantizaciones se generaron sin imatrix.

Los ficheros GGUF incorporan el tokenizer propio de Bilge (identificado como `bilge`) y su plantilla de chat, de modo que el modelo funciona directamente con `llama-cli` y `llama-server` sin configuracion adicional. El ajuste fino introduce un modo de razonamiento hibrido: en preguntas dificiles el modelo genera primero un bloque de etiquetas think y despues la respuesta, comportamiento que puede desactivarse pasando `{"enable_thinking":false}` como argumento de plantilla de chat. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco, con plantilla de chat integrada para uso directo en `llama-cli` y `llama-server`.
- Razonamiento hibrido: modo con etiquetas think para preguntas complejas y modo de respuesta directa cuando se desactiva el thinking.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Ejecucion local sin conexion a internet mediante llama.cpp.
- Servido a traves de API compatible con OpenAI mediante `llama-server` (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas al turco segun los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede mantener dialogos multi-turno en un equipo sin GPU dedicada, ya que la variante Q4_K_M ocupa 5,5 GB y corre con unos 6 GB de RAM, lo que lo hace adecuado para portatiles y estaciones de trabajo modestas.
- Despliegue en entornos sin conectividad: al ejecutarse con llama.cpp de forma totalmente offline, encaja en escenarios con requisitos de privacidad o redes aisladas donde no se puede enviar texto a una API externa.
- Prototipado de chatbots en turco: `llama-server` expone una API compatible con OpenAI en http://localhost:8080, lo que permite integrar el modelo en aplicaciones existentes que ya consumen ese formato sin cambiar el codigo cliente.
- Razonamiento asistido en turco: para consultas que requieren pasos intermedios, el modo con etiquetas think permite obtener una cadena de razonamiento antes de la respuesta; para respuestas rapidas se desactiva el thinking y se reduce la latencia.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M, Q8_0 y BF16 del mismo modelo, sirve para medir en local la perdida de calidad frente a memoria y velocidad antes de fijar una variante en produccion.
- Integracion en herramientas de escritorio y CLI: al ser un unico fichero GGUF con tokenizer y plantilla incluidos, se puede empaquetar en aplicaciones de linea de comandos o escritorio que invoquen `llama-cli` como subproceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es de velocidad de inferencia: aproximadamente 19 tokens/s con la cuantizacion Q4_K_M en un Mac con chip M4.

## Requisitos de hardware

- VRAM/RAM estimada segun la model card: Q4_K_M ~6 GB; Q8_0 ~10,5 GB; BF16 ~19 GB.
- Tamano de fichero: Q4_K_M 5,5 GB; Q8_0 9,6 GB; BF16 18,1 GB.
- Cabe en GPU de consumo: Q4_K_M y Q8_0 son viables en tarjetas con 8-12 GB de VRAM (por ejemplo, RTX 3060/4060 Ti de 12 GB o RTX 4070); BF16 requiere aproximadamente 19 GB y queda fuera de la mayoria de GPU de consumo, siendo adecuado para A100, H100 o ejecucion en CPU con RAM suficiente.
- Despliegue: llama.cpp en version `master` (el autor indica que se necesita esa rama hasta la siguiente release), mediante `llama-cli` para CLI y `llama-server` para API compatible con OpenAI y uso desde navegador.
- Compilacion con soporte CUDA: se indica anadir `-DGGML_CUDA=ON` a cmake en Linux/Windows con NVIDIA.
- Throughput medido: ~19 tokens/s en Q4_K_M sobre M4 (Apple Silicon).
- Parametros de muestreo recomendados, ya guardados en los ficheros: temperature 0.6, top_p 0.9, repeat-penalty 1.0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede situar frente a otros modelos de ~9B en GGUF para llama.cpp, pero sin cifras de rendimiento verificadas no es posible establecer una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct-GGUF | 9.031.693.312 | no disponible | bilge-community-1.0 | GGUF (Q4_K_M, Q8_0, BF16) | Solo turco; thinking hibrido |
| Alternativas de ~9B en GGUF | no disponible | no disponible | no disponible | GGUF | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta orientado exclusivamente al turco segun los metadatos; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera limitado.
- Licencia: se aplica la TÜBİTAK Bilge Community License (`bilge-community-1.0`) junto con una Acceptable Use Policy; es una licencia "other", no una licencia open source estandar, por lo que debe revisarse el texto completo antes de cualquier uso comercial.
- Estado del proyecto: es una construccion comunitaria independiente, sin vinculacion ni respaldo de TÜBİTAK BİLGEM, tal como declara el propio autor.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.
- Dependencia de version: el autor indica que se requiere llama.cpp en `master` hasta la siguiente release, lo que introduce riesgo de incompatibilidad con versiones estables.
- Cuantizacion sin imatrix: las variantes se generaron sin imatrix, por lo que la Q4_K_M puede presentar mayor perdida de calidad que cuantizaciones equivalentes calibradas.
- Ausencia de datos de evaluacion: no hay benchmarks publicados, ni informacion sobre sesgos, tasa de alucinacion o comportamiento en contextos largos; la longitud de contexto no esta disponible.
- Fecha de publicacion: el repositorio figura creado el 2026-12-12, fecha posterior a la actual, lo que conviene verificar antes de tomar el artefacto como estable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo base del ajuste (Instruct): https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo original de TÜBİTAK BİLGEM: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
