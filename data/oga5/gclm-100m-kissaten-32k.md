# oga5/gclm-100m-kissaten-32k

## Resumen

GCLM-100M 32k Kissaten es una familia de modelos de lenguaje compactos de 96,83 M de parametros publicada por oga5, disenada para inferencia 100 % local en navegador. Concretamente, alimenta la aplicacion de chat japones de tematica de cafe "喫茶 栞 (Shiori Kissaten)", que se ejecuta sobre un runtime propio en Rust y WebAssembly con SIMD128 de solo 213 KB y sin dependencias externas.

El modelo resuelve el problema de ejecutar LLM con contexto largo directamente en un navegador con recursos limitados, algo que normalmente exige cuantizacion agresiva y mecanismos de atencion de coste sublineal. Para ello combina un transformer hibrido de 12 capas: 6 capas de DeltaNet/KDA+ (atencion lineal no expansiva, con norma de estado acotada por debajo de 1,0), 4 capas de sliding-window attention con ventana de 4096 tokens y 2 capas de atencion global.

Es relevante en el momento actual porque muestra una tendencia emergente: modelos pequenos, cuantizados a Q4_0 en un formato propietario `.gclm` de 52,3 MB, entrenados con 5.000 M de tokens de japones mas 300 M de mid-training progresivo en contexto largo (4k -> 16k -> 32k), con un tokenizador BPE japones de solo 12.288 entradas, suficiente para modelos de chat especializados en un dominio estrecho sin salir del cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 6 capas KDA+ (DeltaNet simetrico no expansivo) + 4 capas sliding-window attention (W=4096) + 2 capas global attention; 12 capas en total |
| Parametros totales | 96,83 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 entrenados; RoPE con theta=1.000.000 que permite extender hasta 131.072 |
| Tipos de cuantizacion | Q4_0 en formato propietario `.gclm` (52,3 MB por checkpoint) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.gclm` (formato propio cuantizado Q4_0); tokenizer.json (1,0 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 12 capas que alterna tres mecanismos de atencion: 6 capas KDA+ (una variante simetrica no expansiva de DeltaNet que mantiene el coste de atencion lineal en el tiempo y acota la norma del estado por debajo de 1,0 a lo largo de 32.000 tokens), 4 capas de sliding-window attention con ventana de 4096 tokens y 2 capas de atencion global completa. El RoPE usa theta=1.000.000, lo que ofrece margen teorico para extender el contexto hasta 131.072 tokens sin reentrenamiento, aunque el modelo solo fue entrenado hasta 32k.

El preentrenamiento cubre 5.000 M de tokens de japones con scheduler WSD, seguido de 300 M adicionales de mid-training progresivo en contexto largo escalonado en tres fases (4k -> 16k -> 32k). Los datasets sinteticos de SFT de dialogo se generaron con asistencia de Google Gemma-4 (`google/gemma-4-26b-a4b-it`), lo que anade la restriccion de los Gemma Terms of Use sobre ese material de entrenamiento. Se publican dos checkpoints finales, etiquetados sftF3 y sftF4, orientados a distintos equilibrios de calidad conversacional y memoria de contexto.

## Capacidades

- Generacion de texto en japones, orientada a conversacion de dominio acotado (chat de tematica de cafe).
- Razonamiento basico: el benchmark `reasoning` reporta 3/5 en el checkpoint sftF3.
- Memoria de contexto largo: recuperacion tipo needle-in-a-haystack (NIAH) pasa a 4k con el checkpoint sftF3, y evalua 2k/4k/8k con el checkpoint sftF4.
- Evaluacion de memoria conversacional (`memory5`): 3/5 con el checkpoint sftF4.
- Ejecucion local en navegador mediante runtime Rust+WASM SIMD128 minimo (213 KB), sin dependencias externas.
- No hay evidencia disponible sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Chat de tematica especializada embebido en una pagina web: el modelo de 52,3 MB en Q4_0 se carga y ejecuta integramente en el cliente mediante el runtime WASM, sin llamadas a servidor, lo que permite una experiencia de conversacion privada en un cafe tematico o demo de producto.
- Demos educativas de LLM en navegador: al ser un formato `.gclm` propietario de pesos cuantizados y ejecutarse en un runtime de 213 KB, sirve como referencia didactica de inferencia local con SIMD128.
- Recuperacion sobre documentos japoneses cortos: con 32k de contexto entrenado y NIAH validado a 4k, puede emplearse para responder preguntas sobre fichas de producto, menus o textos extensos de hasta unas pocas decenas de miles de tokens.
- Asistente personal offline para japones: al no requerir conexion ni GPU, es adecuado para aplicaciones de productividad o accesibilidad en zonas con conectividad limitada.
- Prototipado de arquitecturas hibridas KDA+ y sliding-window: el codigo y los checkpoints estan bajo Apache 2.0, por lo que permite reproducir y extender los experimentos de atencion lineal acotada.
- Evaluacion de tokenizadores japoneses compactos: el BPE de 12.288 entradas y 1,0 MB es un punto de partida reutilizable para modelos en japones de baja latencia.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes, expresados tal cual los proporciona el autor:

| Checkpoint | `chat_extended40` | `reasoning` | NIAH | `memory5` |
|---|---|---|---|---|
| `gclm_100m_12l_6kda_4swa_2ga_5b_32k_sftF3_q4.gclm` | 27/40 (67,5 %) | 3/5 | 4k pass | no disponible |
| `gclm_100m_12l_6kda_4swa_2ga_5b_32k_sftF4_q4.gclm` | 25/40 (62,5 %) | no disponible | 2k/4k/8k: 3/15 | 3/5 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,1 GB; el checkpoint Q4_0 ocupa 52,3 MB en disco y cabe sobradamente en memoria de dispositivo movil o en el heap del navegador.
- GPU recomendadas: no especificadas; el diseño apunta a ejecucion en CPU (WASM SIMD128) y no requiere GPU dedicada. Con GPU opcional, cabe en cualquier tarjeta consumer, incluida una iGPU.
- Cabe en cualquier GPU consumer y tambien en CPU de portatil o movil; no es necesario A100, H100 ni RTX 4090.
- Opciones de despliegue: el autor proporciona un runtime propio en Rust+WASM (repositorio `oga5/game_chat_llm_small_001`, directorio `cafe_chat_app/`). No se documentan soportes oficiales para vLLM, llama.cpp, Ollama ni TGI porque el formato `.gclm` es propietario.
- Latencia y throughput: no disponibles (no publicados en la informacion proporcionada).

## Comparativa con modelos similares

No se han publicado comparaciones oficiales en la informacion disponible. Como referencia de categoria (modelos de ~100 M de parametros, cuantizados y orientados a inferencia local), podrian considerarse alternativas como Qwen2.5-0.5B-Instruct o SmolLM2-135M, pero ninguna equivalente en tamano, idioma (japones) ni mecanismo de atencion hibrida aparece documentada en la model card del autor.

| Modelo | Parametros | Contexto | Licencia | Ejecucion en navegador | Datos comparativos |
|---|---|---|---|---|---|
| GCLM-100M 32k Kissaten | 96,83 M | 32k (RoPE hasta 131k teoricos) | Apache 2.0 | Si (WASM propio) | chat_extended40 27/40 (sftF3) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio estrecho: entrenado para chat japones de tematica de cafe; puede degradar rapidamente en tareas generales o fuera de su registro conversacional.
- Idioma: solo japones (ja); no hay soporte documentado para castellano ni para otra lengua.
- Riesgo de alucinacion: coherente con un modelo de 96,83 M de parametros; no hay datos de calibracion ni de filtros de contenido publicados.
- Sesgos: no documentados. Los datasets de SFT son sinteticos y generados con asistencia de Gemma-4, por lo que heredaran sesgos del modelo generador.
- Atencion acotada: la ventana KDA+ esta disenada para mantener norma de estado por debajo de 1,0 en 32k; el NIAH solo se valida a 4k en el checkpoint sftF3 y a 2k/4k/8k con resultado 3/15 en sftF4, lo que sugiere recuperacion fiable solo hasta unos miles de tokens en la practica.
- Formato propietario `.gclm`: no es compatible con GGUF, safetensors ni herramientas estandar como llama.cpp u Ollama; la portabilidad esta condicionada al runtime de oga5.
- Licencia mixta: los pesos y el runtime son Apache 2.0, pero los datos sinteticos de SFT generados con Gemma-4 estan sujetos a los Gemma Terms of Use; conviene revisar esos terminos si se reutilizan o redistribuyen los datasets derivados.
- Advertencia de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia externa de estabilidad ni de pruebas de seguridad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oga5/gclm-100m-kissaten-32k
- Repositorio GitHub del runtime y la app: https://github.com/oga5/game_chat_llm_small_001 (subdirectorio `cafe_chat_app/`)
- Modelo de referencia para la generacion de datos sinteticos: `google/gemma-4-26b-a4b-it` (según la model card)
