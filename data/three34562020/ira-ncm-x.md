# Three34562020/ira-ncm-x

## Resumen

IRA-NCM X es un modelo de investigación publicado por el usuario Three34562020 en Hugging Face, cuya model card lo describe como un "modelo combinado" que integra cuatro componentes: un codec de conceptos congelado (procedente de ira-ncm-4b-v8, codec v2) que convierte 512 tokens en códigos de concepto, un "writer" con memoria de conceptos, MoU y RSI que predice el siguiente token, una atención de conceptos sobre la ventana anterior y un planificador de conceptos para la siguiente ventana. El planificador se describe como un objetivo de predicción auxiliar que el writer todavía no consume.

El proyecto se presenta explícitamente como código de investigación experimental, con un proceso de publicación fail-closed basado en umbrales estrictos de validación (perplejidad <= 35.0, precisión de token >= 35%, pérdida de concepto <= 6.0, entre otros) y certificación obligatoria del codec en inglés e hindi antes de entrenar al writer. El repositorio ocupa 9.8 GB y no incluye en la model card datos de arquitectura, número de parámetros, longitud de contexto, licencia ni resultados de benchmarks.

Su relevancia actual es limitada como artefacto de producción: no hay métricas publicadas que demuestren superar los umbrales de calidad, y la propia documentación advierte de que las pruebas en CPU a pequeña escala no establecen calidad de entrenamiento a gran escala ni preparación para producción. Resulta útil únicamente como referencia de ingeniería para experimentos de codecs de conceptos y entrenamiento con compuertas de calidad reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo combinado con codec de conceptos congelado (codec v2), writer con memoria de conceptos, MoU y RSI, atención de conceptos entre ventanas recurrentes y planificador de conceptos; no se detalla la arquitectura interna (transformer, MoE u otra) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible explícitamente; el codec procesa ventanas de 512 tokens y hay atención sobre la ventana anterior |
| Tipos de cuantizacion | no disponible; la documentación menciona evaluación de reconstrucción por prefijos de cuantización, sin detallar formatos |
| Idiomas soportados | inglés (en) e hindi (hi), según los requisitos de certificación multilingüe del codec |
| Licencia | no disponible |
| Formato de pesos | safetensors es el formato mencionado en la documentación para el codec; también aparece `best.pt` para checkpoints del writer (PyTorch) |

## Arquitectura y entrenamiento

La documentación describe un sistema de cuatro piezas: un codec de conceptos congelado que transforma ventanas de 512 tokens en códigos de concepto; un writer que predice el siguiente token a partir de memoria de conceptos, con componentes denominados MoU y RSI; una capa nueva de atención de conceptos sobre la ventana anterior que permite al writer recordar el contexto previo; y un planificador de conceptos para la ventana siguiente, que de momento solo se entrena como objetivo auxiliar y no se utiliza en inferencia. La model card no especifica la arquitectura base del writer ni el número de capas o dimensiones.

El entrenamiento está condicionado por dos compuertas. La primera es una certificación del codec mediante `codec_document_benchmark`, con umbrales iniciales estrictos: 95% de precisión de token, 95% de precisión de carácter, 80% de tasa de secuencia exacta en cada idioma y al menos 20 documentos retenidos por idioma, con verificación del SHA256 del estado del codec. La segunda es una compuerta de publicación (`ira-ncm-x-release-v2`) que exige al menos 100 000 tokens de validación, perplejidad <= 35.0, precisión de token >= 35%, pérdida de concepto <= 6.0, coherencia log-PPL y huellas SHA256 de datos, configuración y checkpoint. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se aportan mediciones de los cambios en el NCM recurrente: la propia documentación indica que deben realizarse benchmarks de velocidad, memoria y retención en contexto largo antes de lanzar un entrenamiento grande.

## Capacidades

- Generación de texto autorregresiva mediante el writer sobre códigos de concepto producidos por el codec.
- Memoria de conceptos entre ventanas mediante atención de conceptos sobre la ventana anterior, orientada a retención en documentos largos.
- Codificación y reconstrucción de tokens a códigos de concepto a través del codec congelado, con benchmarking de reconstrucción completa y ablaciones por prefijo.
- Soporte multilingüe limitado a inglés e hindi en la certificación del codec.
- Auto-mejora mediante el módulo `ira_ncm_x.self_improve`, que ejecuta tareas de práctica y examen en Docker; se advierte que superar las pruebas de tareas no prueba capacidad general.
- Planificación de conceptos para la siguiente ventana como objetivo auxiliar, todavía no consumido por el writer.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, matemáticas ni razonamiento explícito.

## Casos de uso

- Investigación sobre codecs de conceptos: el repositorio permite entrenar y evaluar un codec que comprime ventanas de 512 tokens en códigos, con informes de tasa de reconstrucción exacta, utilización de codebook y tasa de error de carácter. Es adecuado porque el pipeline de benchmark está implementado y mide reconstrucción inferencial sobre datos retenidos.
- Experimentos de memoria entre ventanas: la atención de conceptos sobre la ventana anterior está diseñada para documentos largos; el caso de uso es medir retención de estado recurrente frente a reinicio de estado en ventanas adyacentes, tal como propone la propia documentación.
- Validación de pipelines de publicación con compuertas de calidad: el proyecto sirve como plantilla para implementar compuertas fail-closed con huellas SHA256 y políticas versionadas, aplicable a equipos que necesitan trazabilidad de checkpoints.
- Formación y reproducción de experimentos multilingües inglés-hindi: la certificación obligatoria de documentos retenidos en ambos idiomas permite montar un banco de pruebas reproducible de reconstrucción multilingüe.
- Evaluación de auto-mejora basada en tareas: el módulo de self_improve, ejecutado en Docker con conjuntos de práctica y examen disjuntos de al menos 20 tareas, sirve para estudiar bucles de mejora con separación estricta de datos.
- Benchmarking de sistemas recurrentes en aceleradores: la documentación pide medir tokens/s, memoria pico y latencia a distintas longitudes y tamaños de lote; el proyecto sirve como armazón para esas mediciones, no como modelo listo para servir tráfico real.
- No se recomienda su uso en atención al cliente, generación de código en producción ni otras aplicaciones finales, porque no hay benchmarks ni evidencia de calidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo define umbrales que un checkpoint debe superar para ser elegible para publicación (perplejidad <= 35.0, precisión de token >= 35%, pérdida de concepto <= 6.0, y umbrales de certificación del codec de 95% de precisión de token y de carácter y 80% de secuencia exacta por idioma). La propia documentación aclara que estos umbrales son criterios iniciales y no afirmaciones de rendimiento de vanguardia.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El tamaño del repositorio es de 9.8 GB, pero no se indica el número de parámetros ni los formatos cuantizados disponibles.
- GPU recomendadas: no disponibles; la documentación usa `--device cuda` en los scripts de benchmark y menciona hacer benchmarks en el acelerador objetivo antes de entrenar.
- GPUs de consumo: no hay información que confirme compatibilidad con RTX 4090 u otras tarjetas de consumo.
- Despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Los puntos de entrada son módulos Python (`python -m ira_ncm_x.prepare`, `train`, `self_improve`, `codec_benchmark`, `codec_document_benchmark`), instalación editable con `pip install -e .[dev]` y Docker para el bucle de auto-mejora.
- Latencia y throughput: no disponibles. La documentación propone medir tokens/s, memoria GPU pico y latencia por longitud de secuencia y tamaño de lote, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IRA-NCM X (Three34562020/ira-ncm-x) | no disponible | Ventanas de 512 tokens con atención a la ventana anterior | Sin benchmarks publicados; solo umbrales internos de elegibilidad | no disponible | Hugging Face, 0 descargas y 0 likes; repo de 9.8 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos equivalentes de codecs de conceptos o writers recurrentes en la documentación proporcionada, por lo que no se ofrece una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado experimental: la propia model card declara que es código de investigación y que las pruebas pequeñas en CPU no demuestran calidad de entrenamiento a gran escala, reconstrucción real del codec ni preparación para producción.
- Sin evidencia de calidad: no hay benchmarks publicados; los umbrales de publicación son criterios iniciales y no mediciones contrastadas.
- Planificador sin consumir: el planificador de conceptos solo es un objetivo auxiliar y el writer todavía no lo utiliza, por lo que su beneficio funcional no está demostrado.
- Requisitos estrictos de datos: la certificación exige conjuntos disjuntos por documento, al menos 20 documentos por idioma en inglés e hindi, y 100 000 tokens únicos de validación; un fallo de compuerta bloquea el entrenamiento o la publicación.
- Multiplicidad de riesgos de reproducibilidad: se exige verificar SHA256 de datos, configuración y checkpoint, regenerar informes antiguos y no relajar umbrales mediante flags; incumplir esto impide publicar.
- Licencia no especificada: no se indica si el uso comercial está permitido, por lo que no debe asumirse ningún permiso de explotación.
- Idiomas: la certificación solo contempla inglés e hindi; no hay información sobre otros idiomas, castellano incluido.
- Tamaño y despliegue: el repositorio de 9.8 GB no viene acompañado de número de parámetros ni formatos cuantizados, lo que impide estimar requisitos de VRAM con fiabilidad.
- Riesgo de alucinación y sesgos: no disponibles. No hay documentación sobre evaluación de sesgos ni sobre tasas de alucinación.
- Uso comercial: no disponible; la ausencia de licencia explícita y la naturaleza experimental del proyecto desaconsejan su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Three34562020/ira-ncm-x
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
