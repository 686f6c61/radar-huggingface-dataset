# oaica/oaica-35b-malay-260827

## Resumen

Oaica 35B Malay 260827 (anteriormente `oaica/malay35b-pqm`) es un ajuste de continuacion de preentrenamiento y SFT en malayo del modelo MoE Qwen3.6-35B-A3B, empaquetado en `.pqm`, un formato propietario de precision mixta con empaquetado Marlin para el servidor de inferencia `prism-engine` (Rust/CUDA). Lo desarrolla oaica y lo distribuye BizTransit Sdn Bhd bajo una licencia dual: los pesos base derivados de Qwen siguen siendo Apache-2.0, mientras que el contenedor `.pqm`, la receta CPT/SFT y el motor de inferencia son propietarios.

El modelo mantiene la arquitectura hibrida del base: 40 capas, de las cuales 30 son de atencion lineal Gated DeltaNet y 10 de atencion completa, con 256 expertos enrutados mas 1 compartido por capa MoE y enrutamiento top-8. El vocabulario se amplio en 243 tokens durante el CPT en malayo, hasta 248077. Se distribuye en un unico archivo de ~39.9 GB con ~4.56 bits por peso efectivos, pensado para ejecutarse con offload de expertos a RAM de CPU en GPUs de 8 GB o en A100 80 GB en configuracion de produccion.

Su relevancia es acotada pero concreta: es un modelo de 35B enrutados (A3B) orientado al malayo con un motor de inferencia propio y un formato de cuantizacion no estandar, lo que lo hace interesante para evaluar despliegues en hardware modesto, pero tambien dependiente de un componente propietario que no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion completa; hidden_size=2048, 40 capas |
| Parametros totales | 35B (familia A3B del base; no se detalla el desglose exacto) |
| Parametros activos | ~3B (A3B del base; no se detalla el desglose exacto) |
| Longitud de contexto | No disponible en la model card; la configuracion de ejemplo usa `--max-seq 8192` |
| Tipos de cuantizacion | `.pqm` de precision mixta (Marlin-packed): Q4_K en embeddings, QKV/output/gate y expertos enrutados; Q6_K en experto compartido y `output.weight`; F32 en normas y puertas SSM. ~4.56 BPW efectivos |
| Idiomas soportados | Malayo (ms) e ingles (en) |
| Licencia | Dual: pesos base Apache-2.0; contenedor `.pqm`, receta CPT/SFT y `prism-engine` propietarios (`biztransit-proprietary`) |
| Formato de pesos | `.pqm` (contenedor propietario, no compatible con GGUF, safetensors, vLLM, llama.cpp, Ollama ni transformers) |
| Tokenizador | Sidecar externo `.tok` (`malay35b.tok`), pasado via `PRISMX_TOKENIZER` |
| Vocabulario | 248077 tokens (243 anadidos sobre el base durante CPT) |
| Tamano del repositorio | 39.9 GB |

## Arquitectura y entrenamiento

El backbone es Qwen3.6-35B-A3B, un transformer MoE con atencion hibrida: 30 de las 40 capas emplean Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y las 10 restantes usan atencion completa. Cada capa MoE tiene 256 expertos enrutados mas uno compartido, con enrutamiento top-8. Incluye torre de vision en el base, aunque en este repositorio el modelo es solo texto por defecto y la vision requiere un puente separado (`oaica/qwen36-vision-tower`).

El entrenamiento consistio en continuacion de preentrenamiento (CPT) y ajuste supervisado (SFT) sobre datos en malayo, ampliando el vocabulario en 243 tokens. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los pesos resultantes se reempaquetaron a `.pqm` con empaquetado Marlin y precision mixta; los bytes de los expertos enrutados se almacenan en bruto (`--cpu-moe-passthrough`) para permitir el mismo archivo tanto en residencia completa en VRAM como con offload a RAM de CPU. El modelo razona siempre en un bloque con etiquetas think antes de responder, de ~100 a 900 tokens segun el prompt.

## Capacidades

- Generacion de texto en malayo e ingles, con verificacion de coherencia en ambos idiomas al arrancar.
- Razonamiento aritmetico basico verificado en las pruebas de arranque.
- Modo de razonamiento explicito con etiquetas think; puede ocultarse de `message.content` con `PRISMX_STRIP_THINK_OPENAI=1`.
- API compatible con OpenAI: `POST /v1/completions` y `POST /v1/chat/completions`, con streaming.
- Vision opcional mediante el puente externo `oaica/qwen36-vision-tower` (no incluido en este repositorio; la model card se trunca en esa seccion).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ms y en segun la model card.

## Casos de uso

- Atencion al cliente en malayo: conversaciones multi-turno servidas via API OpenAI-compatible, con el modelo razonando en el bloque think y la respuesta limpia entregada al cliente; adecuado por su enfoque especifico en malayo.
- Generacion de texto en malayo para medios o e-commerce: redaccion de descripciones, resumenes y respuestas con vocabulario ampliado en 243 tokens especificos del idioma.
- Despliegue en hardware modesto: con `--n-cpu-moe 38 --moe-cache-experts 512` cabe en una GPU de 8 GB (medido ~5.8 GB VRAM + ~16 GB RAM host en una RTX 4060 Laptop), lo que permite prototipos y demos locales sin GPU de datacenter.
- Servicio de produccion en A100 80 GB: configuracion medida con `--n-cpu-moe 36 --moe-cache-experts 2048` a 10.9 GB VRAM + 15.2 GiB de RAM host page-locked y ~40 tok/s, util para servir peticiones de texto en malayo con baja huella de VRAM.
- Investigacion de cuantizacion y formatos: el `.pqm` con mezcla Q4_K/Q6_K/F32 y ~4.56 BPW sirve para estudiar el impacto de precision mixta Marlin-packed en modelos MoE.
- Evaluacion comparativa de motores: al no ser compatible con vLLM, llama.cpp ni Ollama, permite analizar el rendimiento de `prism-engine` frente a stacks estandar con el mismo backbone Qwen3.6-35B-A3B.
- Razonamiento aritmetico y tareas de logica simples: verificado en las pruebas de arranque, aunque con las limitaciones de tokenizacion descritas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos son de inferencia: ~40 tok/s en A100 80 GB con la configuracion de produccion (`--n-cpu-moe 36 --moe-cache-experts 2048 --max-batch 1 --max-seq 8192`), y salida coherente en RTX 4060 Laptop de 8 GB con ~5.8 GB de VRAM y ~16 GB de RAM host.

## Requisitos de hardware

- VRAM estimada: ~19 GB para residencia completa de pesos en VRAM (mas scratch de batch); 10.9 GB medidos en A100 80 GB con offload parcial de 36 capas de expertos; ~5.8 GB medidos en RTX 4060 Laptop de 8 GB con offload de 38 capas.
- RAM host: ~15.2 GiB page-locked en la configuracion de produccion en A100; ~16 GB en el caso de 8 GB de VRAM.
- GPUs validadas: A100 (sm_80) y Ada/Ampere (sm_86/sm_89), incluida RTX 4060 Laptop.
- Cabe en GPU de consumo: si, con offload de expertos a RAM de CPU; en una GPU de 8 GB funciona con salida coherente.
- Opciones de despliegue: unicamente `prism-engine` (servidor propietario Rust/CUDA, no incluido en el repositorio). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Throughput: ~40 tok/s en A100 80 GB en la configuracion de produccion. Latencia no disponible.
- Nota de muestreo: usar `temperature >= 0.15`; la decodificacion voraz (`temperature=0`) puede provocar colapso por repeticion o tokens basura en este stack.
- Nota de `max_tokens`: debe cubrir el bloque think (>= 1000 para prosa/malayo, >= 2000 con imagenes), o la respuesta vuelve vacia con `finish_reason: "length"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Oaica 35B Malay 260827 | 35B MoE (~3B activos) | No disponible (ejemplos con 8192) | ms, en | Dual: base Apache-2.0; `.pqm` y motor propietarios | `.pqm` + `prism-engine` |
| Qwen/Qwen3.6-35B-A3B (base) | 35B MoE (~3B activos) | No disponible | No disponible | Apache-2.0 | Pesos estandar; compatible con stacks habituales |
| Alternativas de mismo tamano o tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con otros modelos malayos de tamano similar no esta disponible en la informacion proporcionada. Frente a su propio base Qwen3.6-35B-A3B, la diferencia principal es el CPT/SFT en malayo, la ampliacion de vocabulario y el empaquetado propietario, con la contrapartida de perder compatibilidad con los motores de inferencia estandar.

## Limitaciones y advertencias

- Dependencia critica de `prism-engine`: el formato `.pqm` no se puede leer con vLLM, llama.cpp, Ollama ni transformers; el motor no se incluye en el repositorio y requiere contacto con el proveedor para obtener acceso.
- Tokenizador externo obligatorio: el `.pqm` no embebe tokenizador; sin el sidecar `.tok` via `PRISMX_TOKENIZER` el modelo no arranca.
- Licencia: el contenedor, la receta CPT/SFT y el motor son propietarios de BizTransit Sdn Bhd; su uso comercial requiere licencia separada. Los pesos base siguen bajo Apache-2.0.
- Problema abierto de tokenizacion: se reportan caidas o duplicaciones intermitentes de subpalabras en algunos prompts de codigo y aritmetica, y salida JSON estricta ocasionalmente malformada; hay que validar la salida estructurada aguas abajo.
- Colapso en decodificacion voraz: `temperature=0` puede generar repeticiones o tokens basura; es obligatorio usar `temperature >= 0.15`.
- Razonamiento obligatorio: el modelo siempre genera un bloque think de ~100 a 900 tokens; si `max_tokens` no lo cubre, la respuesta llega vacia con `finish_reason: "length"`.
- Vision no incluida: el modelo es solo texto por defecto; la vision exige el puente `oaica/qwen36-vision-tower`, no incluido en este repositorio (la seccion correspondiente de la model card esta truncada).
- Idiomas limitados a malayo e ingles; no se declara soporte para castellano ni otros idiomas.
- Sin datos de benchmarks publicados, no es posible evaluar su calidad frente a alternativas con cifras objetivas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan tasas; aplican las advertencias habituales de un modelo de 35B con ajuste SFT en un dominio linguistico concreto.
- Orden de argumentos del servidor: el primer argumento posicional es la ruta del modelo y el segundo la direccion de bind; invertirlos hace que el servidor use el bind por defecto `0.0.0.0:8080`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oaica/oaica-35b-malay-260827
- Aviso de licencia y atribucion (NOTICE): https://huggingface.co/oaica/oaica-35b-malay-260827/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Puente de vision (mencionado en la model card): `oaica/qwen36-vision-tower` (sin URL completa en la informacion disponible)
- Paper, blog, demo o repositorio adicionales: no disponible en la informacion proporcionada.
