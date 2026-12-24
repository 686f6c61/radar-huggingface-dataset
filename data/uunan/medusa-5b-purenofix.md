# Uunan/Medusa-5B-PureNoFix

## Resumen

Medusa 5B PureNoFix es un checkpoint experimental publicado por el usuario Uunan en Hugging Face que fusiona de forma forzada los pesos de dos modelos base distintos: google/gemma-2-2b-it y Qwen/Qwen3.5-2B. El resultado es un unico modelo con arquitectura estandar `Gemma2ForCausalLM` de 50 capas y unos 4.483 millones de parametros en `bfloat16`, que se carga sin codigo personalizado ni `trust_remote_code`.

La propuesta es un ejercicio de investigacion sobre fusion de pesos entre arquitecturas heterogeneas: las capas 0 a 25 conservan los pesos exactos de Gemma 2 2B IT y las capas 26 a 49 son capas de texto de Qwen 3.5 convertidas al decodificador de Gemma 2 mediante puentes calibrados en el espacio oculto. El autor advierte explicitamente de que el resultado es un artefacto de investigacion con degradacion sustancial frente a cualquiera de los dos modelos originales.

Es relevante ahora por su valor como referencia tecnica sobre tecnicas de merge forzado y por su empaquetado limpio (un unico `model.safetensors` y un unico tokenizer Gemma 2), aunque no es un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma2ForCausalLM` estandar, 50 capas (26 exactas de Gemma 2 + 24 convertidas de Qwen 3.5) |
| Parametros totales | 4.483.125.504 (~4,48B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la model card no la declara; hereda la configuracion del decodificador Gemma 2) |
| Tipos de cuantizacion | No especificados por el autor; existe una prueba de humo en GGUF Q4_K_M |
| Idiomas soportados | Ingles (en), turco (tr), multilingue |
| Licencia | Gemma Terms of Use (pesos Gemma 2); Apache 2.0 (pesos Qwen 3.5 convertidos); MIT (codigo de empaquetado Medusa) |
| Formato de pesos | Safetensors (`bfloat16`), archivo unico `model.safetensors`; 552 tensores con nombres estandar y sin prefijos |
| Tokenizer | BPE estandar de Gemma 2, vocabulario de 256.000 tokens |
| Prefuncion / precision | `bfloat16` |
| Modelos base | google/gemma-2-2b-it y Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

No existe entrenamiento: el checkpoint se construye por fusion forzada de pesos (`forced-merge`). Las capas 0 a 25 son los pesos exactos de Gemma 2 2B IT. Las capas 26 a 49 son capas de texto de Qwen 3.5 convertidas al decodificador de Gemma 2. La alineacion del espacio oculto emplea puentes calibrados del repositorio Medusa (`l_out-10 -> l_out-11` y `l_out-23 -> l_out-22`) con normalizacion RMS. Las escalas RMSNorm de Qwen se pliegan en las proyecciones y las layer norms convertidas usan escala unitaria (`weight = 0` en la RMSNorm de Gemma 2, de modo que el multiplicador `1 + weight` vale 1); la normalizacion RMS se sigue aplicando.

Las modificaciones sobre las capas convertidas son agresivas y con perdida: se eliminan las puertas de salida de atencion completa y las normas de cabeza q/k de Qwen; las capas de atencion lineal de Qwen (GatedDeltaNet) se aproximan como atencion completa y se descartan sus tensores de convolucion, decaimiento y puerta (`in_proj_z`, `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, norma lineal, puerta de salida de atencion, `q_norm`/`k_norm`). El ancho intermedio de la MLP de Qwen (6144) se rellena con ceros hasta los 9216 de Gemma, y las proyecciones de salida de las capas convertidas se escalan por `qwen_gain = 0.05`. El autor indica que este artefacto no reproduce el enrutamiento dual-backbone `sem-fusion` de Medusa, ni la fusion de prefijos, ni la verificacion cruzada.

## Capacidades

- Generacion de texto autoregresiva en ingles y turco, con soporte multilingue declarado en las etiquetas.
- Resolucion de prompts factuales y aritmeticos cortos: segun el autor, en una prueba de humo con Q4_K_M respondio correctamente a `2+2=4`, `17*23=391` y `Ankara`.
- Conversacion basica (etiqueta `conversational` heredada de los modelos base).
- Carga mediante librerias compatibles con safetensors y Gemma 2 sin `trust_remote_code`.
- Comprobado en el ecosistema Hugging Face: `text-generation-inference` y `endpoints_compatible`.
- No se documenta tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente. Los pesos de vision y MTP de Qwen 3.5 no se incluyen en el checkpoint.

## Casos de uso

- Investigacion sobre fusion de pesos entre arquitecturas heterogeneas: el checkpoint sirve como caso reproducible para estudiar el efecto de aproximar capas GatedDeltaNet como atencion completa y de escalar las proyecciones de salida por 0,05.
- Validacion de pipelines de carga de safetensors con arquitectura Gemma 2: al incluir un unico archivo de pesos, nombres estandar sin prefijos y un tokenizer Gemma 2 estandar, es util para comprobar que un motor de inferencia detecta correctamente la configuracion sin codigo personalizado.
- Pruebas de cuantizacion a GGUF (Q4_K_M u otras) sobre checkpoints fusionados, comparando la degradacion de la generacion corta frente a la larga.
- Comparacion de tokenizers en el mismo modelo: resultado util para medir como el tokenizer Gemma 2 (256.000 tokens) procesa prompts en turco frente a los modelos base.
- Reproduccion de experimentos de alineacion de espacios ocultos con normalizacion RMS, usando los puentes calibrados mencionados en la model card.
- Docencia y divulgacion sobre por que un merge de pesos no equivale a un MoE ni a un ensemble: las limitaciones observadas (repeticion y degradacion en generaciones largas) ilustran el problema.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion real con usuarios, dado el aviso explicito de degradacion sustancial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato empirico es la prueba de humo del autor con GGUF Q4_K_M: prompts cortos factuales y matematicos funcionaron (`2+2=4`, `17*23=391`, `Ankara`), mientras que las generaciones mas largas presentaron repeticion y degradacion.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: alrededor de 9 GB solo para los pesos (el repositorio ocupa 9,0 GB y los 4,48B parametros a 2 bytes por parametro suman ~8,97 GB), mas la cache KV; con cuantizacion de 4 bits el peso ronda los 2,5-3 GB.
- GPU recomendadas: tarjetas con 16-24 GB de VRAM para `bfloat16` (RTX 4090, A10G, L4); A100/H100 sobradas pero innecesarias por el tamano.
- Cabe en GPU de consumo en cuantizacion de 4 bits (por ejemplo RTX 3060 12 GB o RTX 4070 12 GB), aunque no hay datos oficiales de latencia ni de calidad en ese regimen.
- Opciones de despliegue: cualquier motor safetensors compatible con Gemma 2 (transformers con `dtype=torch.bfloat16` y `device_map="auto"`, vLLM, TGI); existe una cuantizacion GGUF Q4_K_M probada por el autor, por lo que llama.cpp y Ollama son viables si se dispone de ese archivo convertido.
- Latencia y throughput: no disponibles. La model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medusa 5B PureNoFix | 4,48B | No disponible | Degradacion sustancial declarada por el autor; solo prompts cortos correctos en Q4_K_M | Gemma + Apache 2.0 + MIT | Hugging Face (0 descargas, 0 likes) |
| google/gemma-2-2b-it | ~2,6B | No disponible en la informacion | Modelo de referencia, publicado por Google | Gemma Terms of Use | Hugging Face, ampliamente soportado |
| Qwen/Qwen3.5-2B | ~2B | No disponible en la informacion | Modelo de referencia del segundo backbone | Apache 2.0 | Hugging Face |
| Qwen3.5-2B con cuantizacion 4 bits | ~2B | No disponible en la informacion | Inferior calidad que en `bfloat16`, pero sin fusion de pesos | Apache 2.0 | Ecosistema GGUF |

El checkpoint fusionado pesa mas del doble que cualquiera de sus dos modelos base y, segun el propio autor, rinde peor que ambos, por lo que no hay ventaja cuantitativa frente a usar cualquiera de los originales.

## Limitaciones y advertencias

- Es un artefacto de investigacion experimental; el autor advierte de "degradacion sustancial" frente a Gemma 2 y Qwen 3.5.
- No reproduce el enrutamiento dual-backbone `sem-fusion`, ni la fusion de prefijos, ni la verificacion cruzada de Medusa.
- En generaciones largas se observan repeticiones y perdida de coherencia; las pruebas con prompts cortos no son representativas.
- Las capas GatedDeltaNet de Qwen se aproximan como atencion completa, con descarte de tensores de estado lineal, lo que elimina la ventaja de eficiencia de las capas originales.
- Se descartan las puertas de salida de atencion, las normas q/k y los pesos de vision y MTP de Qwen 3.5.
- El relleno con ceros del ancho intermedio de la MLP (6144 a 9216) deja dimensiones sin informacion aprendida en las capas convertidas.
- Licencias mixtas y restrictivas: los pesos Gemma 2 quedan sujetos a Gemma Terms of Use y a Gemma Prohibited Use Policy; no basta con la Apache 2.0 de Qwen 3.5 para uso comercial.
- Modelo no afiliado ni respaldado por Google ni por Alibaba Cloud / Qwen.
- Riesgo alto de alucinacion en respuestas largas y de sesgos no evaluados; no hay informes de evaluacion de sesgo ni de seguridad.
- La longitud de contexto efectiva no esta documentada y podria ser menor que la del decodificador Gemma 2 subyacente.
- Cero descargas y cero likes publicos en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- [Hugging Face: Uunan/Medusa-5B-PureNoFix](https://huggingface.co/Uunan/Medusa-5B-PureNoFix)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [Gemma Prohibited Use Policy](https://ai.google.dev/gemma/prohibited_use_policy)
- [Modelo base google/gemma-2-2b-it](https://huggingface.co/google/gemma-2-2b-it)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- Repositorio Medusa: mencionado en la model card sin URL, no disponible
- Paper, blog y demo: no disponibles en la informacion proporcionada
