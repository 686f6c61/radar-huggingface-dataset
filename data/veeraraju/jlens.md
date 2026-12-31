# Veeraraju/jlens

## Resumen

Veeraraju/jlens es un repositorio de lentes de interpretabilidad (J-Lens, J++ Lens y R-Lens) ajustadas sobre las representaciones internas de distintos modelos de lenguaje publicados por terceros: cedar (un Llama-3.3-70B con comportamiento de sandbagging), Llama-3.1-8B-Instruct, Mistral-Small-3.1-24B-Instruct, Qwen2.5-72B-Instruct, Qwen3.5-27B, GLM-4.7-Flash y Gemma-3-27B-it. No es un modelo generativo: es un conjunto de artefactos `.pt` que permiten proyectar activaciones intermedias al espacio de vocabulario (logit lens) y aproximar el jacobiano de la cadena residual para leer representaciones latentes capa a capa.

Lo publica el usuario Veeraraju con codigo y protocolos estandar, siguiendo el arbol de directorios `{slug}/{jlens|jpp|rlens}/Salesforce-wikitext/`. Cada lente se ajusta con fragmentos de WikiText-103, con `max_seq_len=128` y tamanos de lote de dimension (`dim_batch`) entre 4 y 32 segun el modelo, y con un numero de prompts variable: 231 para cedar J-Lens (convergencia anticipada), 302 para Llama-3.1-8B, 500 para Qwen2.5-72B (convergencia, banda de trabajo 55-74), 1000 para Mistral-Small-3.1-24B y 64 para todas las variantes J++ y R-Lens.

Su relevancia es practica para investigacion de interpretabilidad mecanistica: ofrece lentes ya ajustadas para modelos de 8B a 72B, incluyendo un checkpoint de sandbagging poco habitual, lo que ahorra recalcular jacobianos costosos. El repositorio ocupa 181,8 GB en total, lo que refleja el peso de los artefactos por modelo. Licencia Apache-2.0 y etiquetado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer generativo; son lentes de interpretabilidad (J-Lens, J++ Lens, R-Lens) ajustadas sobre las activaciones de modelos transformer base |
| Parametros totales | No disponible (depende del modelo base sobre el que se ajusta cada lente) |
| Parametros activos | No disponible |
| Longitud de contexto | 128 tokens durante el ajuste (`max_seq_len=128`); no es una ventana de inferencia de un LLM |
| Tipos de cuantizacion | No disponible (artefactos `.pt` en precision de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Ingles (etiqueta `en`; los corpus de ajuste son WikiText-103 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con el arbol `slug/{jlens,jpp,rlens}/Salesforce-wikitext/` |

## Arquitectura y entrenamiento

Cada artefacto es una lente ajustada sobre un modelo base concreto. Las J-Lens (`jlens`) aproximan el jacobiano de la cadena residual respecto a la salida, siguiendo el protocolo de jacobian lens; se ajustan sobre WikiText-103 (`Salesforce-wikitext`) con un numero variable de prompts (`n=231` en cedar, `n=302` en Llama-3.1-8B-Instruct, `n=500` en Qwen2.5-72B-Instruct, `n=1000` en Mistral-Small-3.1-24B-Instruct) y distintos `dim_batch` (8, 32, 8 y 4 respectivamente). En cedar y Qwen2.5-72B el ajuste se detuvo por convergencia antes del maximo solicitado de 1000 prompts.

Las J++ Lens y R-Lens usan `n_prompts=64` en todos los casos, con `max_seq_len=128`. Las J++ emplean 8 expertos y distintos modos de propagacion (`lrp_mode=r+experts` en GLM-4.7-Flash, `lrp_mode=rlens` en Gemma-3-27B, Mistral-Small-3.1-24B, cedar, Llama-3.1-8B y Qwen3.5-27B). Las R-Lens son versiones agrupadas (pooled) del ajuste J++: en la mayoria de modelos la R-Lens es el resultado pooled de la J++ correspondiente, mientras que en Llama-3.3-70B-Instruct se describe como un ajuste LRP de cluster unico con jacobiano pooled. No consta RLHF, DPO ni entrenamiento adicional del modelo base: el autor solo ajusta las lentes con codigo y protocolos publicados.

## Capacidades

- Proyeccion logit-lens de estados ocultos al espacio de vocabulario para inspeccionar predicciones intermedias capa a capa.
- Aproximacion jacobiana de la cadena residual (J-Lens) para estimar la influencia de capas intermedias en la salida final.
- Ajuste con propagacion de relevancia y mezcla de expertos (J++ Lens con 8 expertos, `lrp_mode` configurable: `rlens` o `r+experts`).
- Version agrupada (R-Lens) que reduce el coste de los jacobianos agrupando componentes en clusters.
- Cobertura de familias divergentes: Llama (8B y 70B), Mistral Small (24B), Qwen (2.5-72B y 3.5-27B), GLM-4.7-Flash, Gemma-3-27B y el modelo cedar de sandbagging.
- Compatible con la libreria `jlens` (`library_name: jlens`) y con el arbol de directorios estandar de Salesforce-wikitext.
- Soporte para analizar comportamiento anomalo (el cedars sandbagging) mediante lentes ajustadas sobre ese modelo.
- Capacidad analitica en ingles; sin soporte documentado de tool calling, agentes, vision ni audio (al no ser un modelo generativo).

## Casos de uso

- Investigacion de interpretabilidad mecanistica: cargar la J-Lens de Llama-3.1-8B-Instruct y proyectar activaciones por capa para estudiar donde se forma la prediccion del siguiente token, evitando recalcular el jacobiano.
- Auditoria de sandbagging: usar las lentes de cedar para inspeccionar si el modelo representa la respuesta correcta internamente aunque emita una respuesta degradada, un patron relevante en evaluaciones de comportamiento engañoso.
- Analisis comparativo entre familias: aplicar las J-Lens de Llama, Mistral, Qwen, Gemma y GLM sobre el mismo texto (WikiText-103) para comparar como difieren las representaciones latentes entre arquitecturas.
- Depuracion de modelos en produccion: localizar capas donde el modelo base "sabe" algo que luego no verbaliza, usando la proyeccion logit-lens como diagnostico previo a ajustes finos.
- Estudio de tecnicas de atribucion: comparar J-Lens frente a J++ Lens (8 expertos, LRP) y R-Lens (pooled) sobre el mismo modelo (por ejemplo Mistral-Small-3.1-24B, que tiene las tres variantes) para evaluar fidelidad y coste.
- Docencia y formacion: ilustrar en cursos de interpretabilidad como cambia la distribucion de probabilidad del siguiente token a lo largo de las capas usando artefactos ya ajustados.
- Analisis de modelos de 70B en hardware de investigacion: usar la R-Lens de Llama-3.3-70B (ajuste LRP de cluster unico) para reducir el coste computacional frente a un jacobiano completo por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio documenta parametros de ajuste (`n_prompts`, `dim_batch`, `max_seq_len`, modo LRP y convergencia), pero no metricas de fidelidad, perplejidad ni comparativas cuantitativas entre lentes.

## Requisitos de hardware

- VRAM para inferencia: no disponible como numero cerrado. Depende del modelo base sobre el que se aplica la lente (8B hasta 72B) y del artefacto `.pt`. El repositorio completo ocupa 181,8 GB, por lo que el almacenamiento debe preverse en funcion de los slugs que se vayan a descargar.
- Para aplicar una lente sobre Llama-3.1-8B-Instruct se necesita cargar el modelo base (unos 16 GB en fp16) mas el artefacto de la lente; para Qwen2.5-72B-Instruct o Llama-3.3-70B-Instruct, el modelo base en fp16 ronda 140 GB, lo que exige GPUs de 80 GB en paralelo o cuantizacion.
- GPU recomendadas: A100/H100 de 80 GB para los slugs de 70B-72B; RTX 4090 (24 GB) o A100 40 GB para 24B-27B en precision reducida; RTX 4090 o incluso GPUs de 16-24 GB para el slug de 8B.
- Cabe en GPU consumer para el slug `llama-3.1-8b-it` (con cuantizacion del modelo base) y potencialmente para Mistral-Small-3.1-24B y Gemma-3-27B en cuantizacion de 4 bits; no cabe en consumer para los slugs de 70B-72B salvo cuantizacion agresiva y offload.
- Despliegue: la libreria `jlens` es la via documentada; tambien es posible cargar los `.pt` con PyTorch y las activaciones con Hugging Face Transformers. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, al no ser pesos de un LLM.
- Latencia y throughput: no disponibles. El ajuste de las lentes se hizo con `dim_batch` entre 4 y 32 y `max_seq_len=128`, lo que da una idea del perfil de memoria durante el calculo jacobiano, pero no se publican tiempos.

## Comparativa con modelos similares

| Aspecto | Veeraraju/jlens | Lentes de interpretabilidad de acceso publico (genericas) | Libreria jlens de referencia |
|---|---|---|---|
| Tipo | Repositorio de lentes ajustadas (J, J++, R) | Artefactos de logit lens sueltos (no disponibles en esta busqueda) | Codigo y protocolos base |
| Modelos cubiertos | cedar, Llama-3.1-8B, Llama-3.3-70B, Mistral-Small-3.1-24B, Qwen2.5-72B, Qwen3.5-27B, GLM-4.7-Flash, Gemma-3-27B | No disponible | No disponible |
| Prompt de ajuste | 64 a 1000, WikiText-103, `max_seq_len=128` | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Tamanos publicados | 181,8 GB totales, 14 artefactos `.pt` | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada sobre repositorios comparables especificos; la comparativa se limita a la categoria (artefactos de interpretabilidad para LLM abiertos).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razona; usarlo como LLM seria un error de categoria.
- Las lentes se ajustan sobre WikiText-103 en ingles con `max_seq_len=128`, por lo que su fidelidad fuera de ese dominio (codigo, multilingue, secuencias largas) no esta validada.
- El numero de prompts de ajuste es modesto en las variantes J++/R-Lens (`n=64`) y desigual entre modelos; la calidad comparativa entre lentes no esta documentada.
- Algunos ajustes se detuvieron antes de los 1000 prompts solicitados (`n=231` en cedar, `n=500` en Qwen2.5-72B): conviene revisar convergencia antes de usarlos en estudios cuantitativos.
- La combinacion de lentes sobre modelos de terceros hereda las licencias y restricciones de esos modelos base; la Apache-2.0 del repositorio no exime de cumplir las condiciones de Llama, Mistral, Qwen, GLM o Gemma.
- El modelo cedar proviene de `sandbagging-games`; los resultados sobre el reflejan un modelo con comportamiento anomalo y no deben extrapolarse a modelos estandar.
- Tamanos muy grandes de repositorio (181,8 GB) y artefactos `.pt` sin cuantizar implican costes de descarga y memoria relevantes.
- No hay resultados de benchmarks ni metricas de fidelidad de las lentes; la utilidad debe validarse por el usuario en su tarea.
- El README esta parcialmente truncado en la informacion disponible; pueden faltar slugs o variantes no listadas.

## Enlaces

- [Hugging Face - Veeraraju/jlens](https://huggingface.co/Veeraraju/jlens)
- [Arbol cedar](https://huggingface.co/Veeraraju/jlens/tree/main/cedar)
- [Arbol llama-3.1-8b-it](https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.1-8b-it)
- [Arbol mistral-small-3.1-24b-it](https://huggingface.co/Veeraraju/jlens/tree/main/mistral-small-3.1-24b-it)
- [Arbol qwen2.5-72b-it](https://huggingface.co/Veeraraju/jlens/tree/main/qwen2.5-72b-it)
- [Arbol glm-4.7-flash](https://huggingface.co/Veeraraju/jlens/tree/main/glm-4.7-flash)
- [Arbol gemma-3-27b-it](https://huggingface.co/Veeraraju/jlens/tree/main/gemma-3-27b-it)
- [Arbol llama-3.3-70b-it](https://huggingface.co/Veeraraju/jlens/tree/main/llama-3.3-70b-it)
- [Arbol qwen3.5-27b](https://huggingface.co/Veeraraju/jlens/tree/main/qwen3.5-27b)
- [Modelo cedar de sandbagging-games](https://huggingface.co/sandbagging-games/cedar)
- [cedar_jacobian_lens_n231.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/jlens/Salesforce-wikitext/cedar_jacobian_lens_n231.pt)
- [Llama-3.1-8B-Instruct_jacobian_lens_n302.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/jlens/Salesforce-wikitext/Llama-3.1-8B-Instruct_jacobian_lens_n302.pt)
- [Mistral-Small-3.1-24B-Instruct-2503_jacobian_lens_n1000.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/jlens/Salesforce-wikitext/Mistral-Small-3.1-24B-Instruct-2503_jacobian_lens_n1000.pt)
- [Qwen2.5-72B-Instruct_jacobian_lens_n500.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/qwen2.5-72b-it/jlens/Salesforce-wikitext/Qwen2.5-72B-Instruct_jacobian_lens_n500.pt)
- [glm-4.7-flash_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/glm-4.7-flash/jpp/Salesforce-wikitext/glm-4.7-flash_jpp_lens_n64.pt)
- [gemma-3-27b-it_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/gemma-3-27b-it/jpp/Salesforce-wikitext/gemma-3-27b-it_jpp_lens_n64.pt)
- [mistral-small-3.1-24b-it_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/jpp/Salesforce-wikitext/mistral-small-3.1-24b-it_jpp_lens_n64.pt)
- [mistral-small-3.1-24b-it_rlens_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/mistral-small-3.1-24b-it/rlens/Salesforce-wikitext/mistral-small-3.1-24b-it_rlens_lens_n64.pt)
- [glm-4.7-flash_rlens_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/glm-4.7-flash/rlens/Salesforce-wikitext/glm-4.7-flash_rlens_lens_n64.pt)
- [llama-3.3-70b-it_rlens_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.3-70b-it/rlens/Salesforce-wikitext/llama-3.3-70b-it_rlens_lens_n64.pt)
- [cedar_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/jpp/Salesforce-wikitext/cedar_jpp_lens_n64.pt)
- [cedar_rlens_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/cedar/rlens/Salesforce-wikitext/cedar_rlens_lens_n64.pt)
- [llama-3.1-8b-it_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/jpp/Salesforce-wikitext/llama-3.1-8b-it_jpp_lens_n64.pt)
- [llama-3.1-8b-it_rlens_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/llama-3.1-8b-it/rlens/Salesforce-wikitext/llama-3.1-8b-it_rlens_lens_n64.pt)
- [qwen3.5-27b_jpp_lens_n64.pt](https://huggingface.co/Veeraraju/jlens/resolve/main/qwen3.5-27b/jpp/Salesforce-wikitext/qwen3.5-27b_jpp_lens_n64.pt)
