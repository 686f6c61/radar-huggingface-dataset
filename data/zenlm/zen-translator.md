# zenlm/zen-translator

## Resumen

Zen Translator es un modelo de traducción multilingüe desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, presentado bajo el paraguas del proyecto Zen LM. Según su model card, soporta más de 100 pares de idiomas y está pensado para pipelines de traducción, incluyendo un componente experimental de voz. El repositorio ocupa 2,6 GB y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las condiciones estándar de dicha licencia.

El modelo declara 7.000 millones de parámetros y una arquitectura denominada "Zen MoDE", si bien la model card no ofrece detalles técnicos sobre qué implica exactamente esa denominación ni sobre el entrenamiento realizado. El pipeline declarado en Hugging Face es `translation` y la librería es `transformers`, con etiquetas que lo asocian al ecosistema Hanzo/Zen y a la traducción multilingüe. El autor advierte explícitamente de que el repositorio contiene componentes y código de un pipeline de voz experimental y recomienda utilizar Zen Translate para traducción de texto independiente.

El interés actual del modelo reside en su combinación de tamaño (7B), licencia permisiva y cobertura declarada de más de 100 pares lingüísticos, aunque la documentación pública es muy escasa: no hay datos de entrenamiento, benchmarks ni detalles de despliegue. Con solo 60 descargas y 1 like en el momento de la consulta, se trata de un modelo recién publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen MoDE (según model card; detalles no disponibles) |
| Parametros totales | 7B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | etiqueta `en` en Hugging Face; la model card declara soporte para más de 100 pares de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 2,6 GB, librería `transformers`; no se especifica cuantización ni formato explícito) |

## Arquitectura y entrenamiento

La model card indica que el modelo emplea una arquitectura llamada "Zen MoDE" con 7.000 millones de parámetros. No se aporta información sobre si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura híbrida con attention linear u otra variante; tampoco se detalla el número de capas, dimensión de hidden states, número de cabezas de atención ni si incorpora decodificación especulativa.

No hay datos públicos sobre el corpus de entrenamiento (número de tokens, composición, idiomas de origen), ni sobre procesos de alineación como RLHF, DPO o instruction tuning. Tampoco se describe el funcionamiento del componente de voz experimental mencionado en la model card, más allá de señalar que el repositorio incluye "speech components and code".

## Capacidades

- Traducción multilingüe: la model card declara soporte para más de 100 pares de idiomas, con pipeline `translation`.
- Traducción de texto en el ecosistema `transformers`.
- Componente experimental de voz y pipeline de traducción hablada (según la advertencia de la model card).
- Acceso vía API compatible con chat completions en `api.hanzo.ai` (modelo `zen-translator`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas de Hugging Face).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No se documentan capacidades de visión, audio más allá del componente experimental citado, matemáticas ni generación de código.

## Casos de uso

- Traducción de documentación técnica: el modelo se puede invocar mediante la API de chat completions de Hanzo o cargarlo con `transformers` para traducir fichas, guías y README entre los pares de idiomas declarados en la model card.
- Localización de contenido web: para sitios con múltiples idiomas, permite procesar lotes de cadenas y traducirlas en pipelines batch utilizando el pipeline `translation` de `transformers`.
- Atención al cliente multilingüe: integrándolo en una plataforma de soporte, puede traducir mensajes entrantes y respuestas salientes entre los más de 100 pares de idiomas indicados por el autor.
- Preprocesado de datasets multilingües para investigación: útil para normalizar y alinear corpus en distintos idiomas antes de entrenar modelos propios, siempre que se valide la calidad de la traducción mediante muestreo manual.
- Traducción en pipelines de voz experimentales: la model card señala que el repositorio contiene componentes de voz, por lo que puede emplearse en prototipos de traducción hablada dentro de ese pipeline, asumiendo su carácter experimental.
- Prototipos internos en entornos con licencia permisiva: al estar bajo Apache 2.0, es apto para pruebas de concepto dentro de productos comerciales sin obligaciones de copyleft, siempre que se supervise la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 2,6 GB, aunque la model card declara 7B de parámetros; esa discrepancia sugiere pesos posiblemente cuantizados, pero no se confirma en la documentación.
- VRAM estimada: no disponible de forma oficial. Como referencia general para un modelo de 7B, la inferencia en fp16 requiere del orden de 14-16 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a 8 GB y 4-6 GB respectivamente, aunque el modelo no documenta formatos GGUF ni cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la documentación. Para un 7B en fp16 encajarían GPUs con 16 GB o más, como RTX 4080/4090, A10G, L4, A100 o H100.
- Cabe en GPU de consumo si se dispone de cuantización adecuada; sin embargo, el autor no publica versiones GGUF ni confirma compatibilidad con `llama.cpp` u Ollama.
- Opciones de despliegue: la model card propone el uso vía API en `api.hanzo.ai` y la librería `transformers`. No menciona vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen Translator | 7B | no disponible | >100 pares según model card | Apache 2.0 | Hugging Face, API Hanzo |
| Zen Translate | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor para texto) |
| Otros modelos de traducción 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de modelos alternativos en la información proporcionada. La única referencia interna es Zen Translate, que el propio autor recomienda para traducción de texto independiente frente al componente de voz experimental del repositorio actual.

## Limitaciones y advertencias

- Documentación muy escasa: no hay detalles de entrenamiento, benchmarks, longitud de contexto ni requisitos de inferencia, lo que dificulta evaluar el rendimiento real.
- Carácter experimental del pipeline de voz: la model card advierte explícitamente de que el repositorio contiene componentes de voz experimentales y recomienda usar Zen Translate para texto.
- Inconsistencia de metadatos: Hugging Face lista el idioma como `en`, mientras la model card afirma más de 100 pares de idiomas; la cobertura real debe validarse empíricamente.
- Discrepancia de tamaño: el repo pesa 2,6 GB frente a los 7B declarados, lo que sugiere cuantización u otra configuración no documentada.
- Ausencia de benchmarks y de validación comunitaria (60 descargas, 1 like), con riesgo elevado de alucinación en idiomas poco representados si no se supervisa.
- Sin información sobre sesgos lingüísticos o culturales introducidos por el corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio para cumplir con los requisitos de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-translator
- Colección Zen Translator Spoken Translation: https://huggingface.co/collections/zenlm/zen-translator-spoken-translation
- Modelo Zen Translate (recomendado para texto): https://huggingface.co/zenlm/zen-translate
- Sitio del proyecto Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Consola de API Hanzo: https://console.hanzo.ai
