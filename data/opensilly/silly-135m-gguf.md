# OpenSilly/Silly-135M-GGUF

## Resumen

Silly-135M-GGUF es una distribucion en formato GGUF del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el proyecto OpenSilly bajo el identificador `OpenSilly/Silly-135M-GGUF`. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explicitamente que no ha realizado entrenamiento adicional y que conserva los parametros aprendidos de SmolLM2-135M-Instruct, modificando unicamente los metadatos del GGUF (`general.name`, plantilla de chat y prompt de sistema por defecto: "Your name is Silly from OpenSilly.com.") y ofreciendo distintas cuantizaciones.

El modelo se presenta como una IA de comedia con 134.515.008 parametros (aproximadamente 135M), pensada para entretenimiento y para ejecutarse integramente en el navegador mediante llama.cpp y wllama. Su propuesta es inversamente proporcional a su tamano: en lugar de usar un modelo grande en servidor para generar chistes, emplea un modelo minusculo de 135M que intenta sonar enciclopedico y falla de forma comica. Es relevante en el ecosistema open source como ejemplo de distribucion ligera (repo de 0,4 GB, archivos GGUF de entre 77,6 MB y 144,8 MB) lista para entornos sin GPU y para demos web privadas sin login.

Al estar construido sobre SmolLM2-135M-Instruct, hereda las capacidades reales de ese modelo base: generacion de texto corta en ingles, contexto de 2.048 tokens y conocimiento muy limitado. La capa de "silly" es de marca y configuracion, no de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 (aproximadamente 135M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card no especifica; el modelo base SmolLM2 usa 2.048 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q4_K_M (105,5 MB), Q2_K (88,2 MB), Q4_0 `--pure` (77,6 MB), Q8_0 (144,8 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / wllama) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de SmolLM2-135M-Instruct: un transformer decoder-only con atencion por grupos y tokenizador propio de Hugging Face, aqui empaquetado en GGUF para su ejecucion con llama.cpp. El autor indica expresamente que **no ha habido entrenamiento ni fine-tuning adicional**: los pesos son los de SmolLM2-135M-Instruct, sujetos solo al proceso de cuantizacion. Las unicas diferencias respecto al original son los metadatos GGUF (`general.name` actualizado a "Silly-135M (OpenSilly.com)") y la plantilla de chat, cuyo prompt de sistema por defecto se ha parcheado a "Your name is Silly from OpenSilly.com.".

No se documentan datos de entrenamiento propios, fases de RLHF/DPO adicionales ni innovaciones tecnicas especificas mas alla del proceso estandar de cuantizacion de llama.cpp. El autor recomienda unos parametros de muestreo concretos: temperature 0,85, top_p 0,9, top_k 40, repeat_penalty 1,15 y repeat_last_n 128, que favorecen respuestas variadas y algo erraticas, coherentes con el objetivo de comedia.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas y frecuentemente incorrectas por el tamano del modelo base.
- Carga en el navegador mediante wllama y llama.cpp, sin servidor ni login.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el pipeline `text-generation` de Hugging Face.
- Uso como modelo de demostracion de IA de comedia: respuestas absurdas, invencion de hechos y humor involuntario.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Demo interactiva en navegador: el modelo, en cuantizacion Q4_K_M (105,5 MB) o Q4_0 (77,6 MB), se carga con wllama y permite ofrecer un chatbot de comedia 100 % local y privado, sin login y sin coste de servidor.
- Chatbot de entretenimiento para webs y eventos: respuestas impredecibles y graciosas que no requieren GPU ni infraestructura cloud, ideales para stands, demos o paginas de marca.
- Generacion de contenido humoristico: produccion de respuestas absurdas, definiciones inventadas y textos parodicos que el autor enmarca como "humor a costa de la IA".
- Pruebas de robustez y evaluacion de modelos diminutos: util como baseline para medir alucinacion, coherencia y seguimiento de instrucciones en modelos de 135M en ingles.
- Prototipado de interfaces conversacionales offline: permite a desarrolladores integrar una UI de chat funcional en entornos sin red o con recursos muy limitados antes de escalar a modelos mayores.
- Educacion y divulgacion: ejemplo didactico de cuantizacion GGUF, plantillas de chat y distribucion de modelos en Hugging Face con licencia Apache-2.0.

## Benchmarks y rendimiento

La unica tabla de benchmarks presente en la informacion proporcionada es una tabla parodica y no cientifica publicada por el autor. No hay resultados de benchmarks reales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Benchmark (parodia del autor) | Modelos frontier (referencia del autor) | Silly-135M |
|---|---|---|
| SWE-bench Verified | ~80% | 0,0% |
| MMLU-Pro | ~89% | 2,4% |
| AIME26 | ~94% | 1,0% |
| GPQA Diamond | ~87% | 0,7% |
| Reconocer incertidumbre | Alto | 0,0% |
| Inventar eventos historicos | Bajo | 100,0% |
| Riesgo de reemplazo laboral | Alto | 0,0% |
| Coste de uso | 20–200 USD/mes | 0 USD |

El propio autor advierte que se trata de una tabla "completamente poco cientifica" y de caracter parodico; no debe tomarse como evaluacion tecnica. Para datos reales del modelo base, habria que consultar la model card de SmolLM2-135M-Instruct, no incluida en esta informacion.

## Requisitos de hardware

- VRAM estimada: inferior a 200 MB en todas las cuantizaciones; los archivos van de 77,6 MB (Q4_0 pure) a 144,8 MB (Q8_0).
- GPU: no requiere GPU dedicada; funciona integramente en CPU, y tambien en navegador mediante wllama (WebAssembly), con aceleracion opcional por WebGPU segun el soporte del entorno.
- Cabe en cualquier GPU consumer, incluidos portatiles sin GPU dedicada e incluso en moviles modernos, dado el tamano inferior a 150 MB.
- Opciones de despliegue: llama.cpp (`llama-cli -m silly-135m-q4_k_m.gguf -cnv`), wllama en navegador, y cualquier runtime compatible con GGUF (Ollama, TGI con adaptador GGUF, servidores locales de llama.cpp). El tag `endpoints_compatible` indica compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia muy rapida incluso en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Silly-135M-GGUF | 134.515.008 (135M) | No disponible en esta ficha | Ingles | Apache-2.0 | GGUF | Cuantizaciones de 77,6 a 144,8 MB; sin entrenamiento adicional propio |
| SmolLM2-135M-Instruct | 135M | No disponible en esta informacion (2.048 tokens segun el modelo base, no confirmado aqui) | Ingles | Apache-2.0 | Safetensors, GGUF | Modelo base original de Hugging Face; mismo rendimiento real que Silly-135M |
| SmolLM2-360M-Instruct | 360M | No disponible en esta informacion | Ingles | Apache-2.0 | Safetensors, GGUF | Alternativa del mismo autor con mayor capacidad y mayor tamano |
| Qwen2.5-0.5B-Instruct | 500M | No disponible en esta informacion | Multilingue | Apache-2.0 | Safetensors, GGUF | Alternativa mas capaz y multilingue, pero mas pesada y sin enfoque de comedia |

## Limitaciones y advertencias

- Modelo de 135M parametros: conocimiento muy limitado, alucinacion frecuente y errores factuales sistematicos, documentados por el propio autor ("inventa hechos, malinterpreta preguntas").
- Uso previsto exclusivamente como entretenimiento; el autor prohibe explicitamente su uso para consejo medico, legal, financiero, de seguridad o del mundo real.
- Solo ingles; no hay soporte multilingue.
- No se documenta tool calling, agentes, vision, audio ni razonamiento extendido.
- La ventana de contexto exacta no esta disponible en la informacion proporcionada, lo que limita el diseno de aplicaciones con contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de SmolLM2-135M-Instruct hay que mantener la atribucion a Hugging Face y conservar los avisos de licencia.
- La capa "silly" no implica ningun cambio en los pesos; cualquier evaluacion de calidad debe hacerse sobre el modelo base SmolLM2-135M-Instruct.
- Los benchmarks publicados son parodicos y no deben citarse como metricas reales.
- El autor incluye una advertencia humoristica ("Silly AI puede ocasionalmente ser correcta; por favor, informe de tales incidentes") que refleja la baja fiabilidad factual del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSilly/Silly-135M-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Demo en navegador: https://opensilly.com
- X / Twitter del proyecto: https://x.com/opensillycom
