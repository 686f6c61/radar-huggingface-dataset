# neuronpedia/jacobian-lens

## Resumen

El repositorio `neuronpedia/jacobian-lens` de Neuronpedia no es un modelo generativo al uso, sino una coleccion de artefactos de interpretabilidad mecanica: matrices de lentes jacobianas (Jacobian Lens), J++ Lenses y R-Lenses ya ajustadas para distintos modelos base, entre ellos `thinkingmachines/Inkling-2-Mini`. Cada lente es un mapa lineal que permite proyectar activaciones internas de un transformer hacia el espacio de vocabulario y observar que tokens se "favorecen" en cada capa.

El repositorio tiene un tamano de 140,1 GB y agrupa lentes de decenas de modelos (familias Gemma 2, Gemma 3, Gemma 4, Llama 3.1 y 3.3, GPT-2, gpt-oss-20b, DeepSeek-V4-Flash, Olmo-3, Dolos-1.5B, Inkling-2-Mini). Las lentes de Inkling-2-Mini se ajustaron sobre 64 prompts de `Salesforce/wikitext` (`wikitext-103-raw-v1`) de 128 tokens cada uno, y estan marcadas como ajustadas por Neuronpedia.

Su relevancia actual radica en que estandariza y distribuye lentes jacobianas precalculadas que antes habia que entrenar por cuenta propia, y las integra con el visor web de Neuronpedia en `https://neuronpedia.org/jlens`. La licencia es mixta ("mixed / other"), con creditos por lent separados en ficheros `CREDIT.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad (mapas lineales jacobianos: Jacobian Lens, J++ Lens, R-Lens) para modelos transformer; no es un modelo generativo |
| Parametros totales | No disponible (el repositorio es una coleccion de mapas; 140,1 GB en total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los ajustes de Neuronpedia usan prompts de 128 tokens) |
| Tipos de cuantizacion | No disponible; los mapas se distribuyen en fp32 y algunos fueron convertidos a fp16 por el autor |
| Idiomas soportados | No disponibles |
| Licencia | Mixta ("other", licencia "mixed"); enlace: https://huggingface.co/neuronpedia/jacobian-lens#license |
| Formato de pesos | safetensors en el repo; los ficheros de lente citados usan extension `.pt` (PyTorch) y rutas como `inkling-2-mini/jlens/Salesforce-wikitext/Inkling-2-Mini_jacobian_lens.pt` |

## Arquitectura y entrenamiento

Las lentes se entrenaron con la libreria de codigo abierto de Anthropic `Jacobian Lens` (https://github.com/anthropics/jacobian-lens), que tambien sirve para cargar la lente y abrir un visualizador local. El procedimiento de ajuste de Neuronpedia lee hasta 1.000 prompts de `Salesforce/wikitext` (`wikitext-103-raw-v1`) de 128 tokens cada uno y detiene el ajuste cuando los mapas dejan de cambiar; el campo "Prompts" de la tabla indica cuantos prompts se usaron finalmente en cada caso. Para `thinkingmachines/Inkling-2-Mini` se registran 64 prompts.

Algunas lentes fueron ajustadas por terceros (por ejemplo, Camila Blank para DeepSeek-V4-Flash, o bubskee / Team Iron Golem para Dolos-1.5B) y cada una lleva un `CREDIT.md` junto al fichero con el autor y enlaces a las fuentes. Neuronpedia no modifico los mapas de terceros, salvo en algunos casos la conversion de fp32 a fp16, detallada en cada `CREDIT.md`. No se documenta en la model card informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni decodificacion especulativa, porque no aplica a un artefacto de analisis.

## Capacidades

- Proyeccion de activaciones internas de capas concretas al espacio de vocabulario mediante la Jacobian Lens, util para inspeccionar "workspace" conceptual.
- Variantes J++ Lens y R-Lens asociadas al mismo modelo base.
- Carga programatica con la libreria `anthropics/jacobian-lens` y visualizacion local.
- Exploracion web de las lentes en `https://neuronpedia.org/jlens`.
- Cobertura multi-modelo: lentes para Gemma 2 (2B, 9B, 27B, con y sin `-it`), Gemma 3 (270m, 1B, 4B, 12B, 27B, pt e it), Gemma 4 (E2B, E4B, 31B), Llama 3.1-8B y 8B-Instruct, Llama 3.3-70B-Instruct, GPT-2 small, gpt-oss-20b, DeepSeek-V4-Flash, Olmo-3-1025-7B, Dolos-1.5B e Inkling-2-Mini.
- Trazabilidad de autorias mediante ficheros `CREDIT.md` por lente.

## Casos de uso

- Auditoria de representaciones internas de un modelo antes de desplegarlo: cargar la lente jacobiana y observar que tokens se activan por capa para detectar circuitos asociados a comportamientos concretos.
- Investigacion en interpretabilidad mecanica comparada: usar las mismas lentes sobre modelos de distinta escala (por ejemplo gemma-2-2b frente a gemma-2-27b) para estudiar como evoluciona la representacion con el tamano.
- Analisis de modelos de terceros sin infraestructura de ajuste propia: el repositorio ya incluye lentes precalculadas para Llama 3.1, Llama 3.3, gpt-oss-20b, Olmo y otros, ahorrando el coste de entrenar los mapas.
- Depuracion de respuestas anomalas: visualizar con la lente en que capa se favorece un token inesperado para acotar el fenomeno antes de disenar un ajuste.
- Demostraciones docentes y formacion: el visor de Neuronpedia permite seguir paso a paso como un transformer "piensa" un token sin necesidad de GPU local.
- Reproduccion de experimentos: cada lente viene acompanada de `CREDIT.md` con fuente y cambios (como cast a fp16), lo que facilita la replicabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para cargar una lente individual: no disponible de forma general; depende del modelo base al que corresponde el mapa (las lentes de modelos de 27B o 70B implican matriz de mayor dimension que las de modelos de ~1B).
- El repositorio completo ocupa 140,1 GB en disco; es recomendable descargar solo la carpeta `<modelo>/jlens/` concreta con `huggingface-cli download` y filtro por subdirectorio.
- GPU recomendadas: no disponibles; la carga de un mapa individual en CPU es viable, mientras que la extraccion de activaciones del modelo base requiere GPU acorde al tamano del modelo (por ejemplo, A100/H100 para modelos de 27B-70B en precision completa).
- Cabe en consumer GPU para modelos base pequenos (270m, 1B, 2B) en fp16; para modelos de 27B o 70B no es viable en consumer sin cuantizacion del modelo base.
- Opciones de despliegue: libreria `anthropics/jacobian-lens` para carga y visualizacion local; el servicio web `neuronpedia.org/jlens` para exploracion sin despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | `neuronpedia/jacobian-lens` | Lentes jacobianas autoajustadas | Visualizacion via Neuronpedia |
|---|---|---|---|
| Contenido | Coleccion de lentes precalculadas para decenas de modelos | Solo el modelo que el usuario entrene | No aplica (es un visor) |
| Coste de ajuste | Cero (ya hecho) | Alto (requiere ejecutar el ajuste) | Cero |
| Cobertura de modelos | Amplia (Gemma, Llama, GPT-2, gpt-oss, Inkling, etc.) | Limitada a lo que ajustes | Depende del catalogo |
| Licencia | Mixta, con creditos por lente | La del usuario | La del servicio |
| Reproducibilidad | Alta (CREDIT.md por lente) | Depende del script | No aplica |

No se dispone de datos para comparar numericamente frente a alternativas equivalentes, ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de generacion: no debe usarse como LLM ni para tareas de texto.
- La licencia es "mixed / other" con condiciones especificas en `https://huggingface.co/neuronpedia/jacobian-lens#license`; conviene revisarla antes de uso comercial o redistribucion.
- Las lentes ajustadas por terceros pueden haber sido convertidas de fp32 a fp16; los cambios exactos estan en el `CREDIT.md` de cada carpeta. Esa conversion introduce pequenas diferencias numericas respecto al ajuste original.
- El ajuste de Neuronpedia usa como maximo 1.000 prompts de `wikitext-103-raw-v1` de 128 tokens; las lentes pueden no capturar fenomenos fuera de ese dominio o de secuencias mas largas.
- El numero de prompts varia mucho por lente (por ejemplo, 25 para DeepSeek-V4-Flash frente a 861 para Gemma-4-31B), lo que implica calidades de ajuste no comparables entre modelos.
- No se documenta el comportamiento de las lentes para idiomas distintos del ingles presente en wikitext.
- Riesgo de interpretacion erronea: la lente es una aproximacion lineal y no garantiza que la proyeccion refleje el mecanismo causal real; debe contrastarse con tecnicas de intervencion.
- El repositorio completo es muy grande (140,1 GB); descargarlo entero es costoso y probablemente innecesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neuronpedia/jacobian-lens
- Licencia: https://huggingface.co/neuronpedia/jacobian-lens#license
- Visor de lentes jacobianas en Neuronpedia: https://neuronpedia.org/jlens
- Libreria de Anthropic: https://github.com/anthropics/jacobian-lens
- Dataset de ajuste: https://huggingface.co/datasets/Salesforce/wikitext
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
