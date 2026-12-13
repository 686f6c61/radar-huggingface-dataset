# stdlogits/drowse-web-gemma3-1b-instruments

## Resumen

`stdlogits/drowse-web-gemma3-1b-instruments` es un paquete de artefactos de interpretabilidad para el modelo Gemma 3 1B, publicado por stdlogits como complemento opcional del paquete principal `stdlogits/drowse-web-gemma3-1b`. No es un checkpoint de Transformers ni un modelo generativo entrenado desde cero, sino un conjunto de matrices y estadísticas ajustadas sobre las activaciones de Gemma 3 1B para su uso en el navegador mediante WebGPU.

El paquete incluye dos lentes propietarias de drowse (R lens y S lens), lecturas y contrastes por capa para neuronas y cabezas de atención (unidades), y una reempaquetado de los autoencoders dispersos Gemma Scope 2 de Google DeepMind correspondientes al flujo residual tras la capa 13 (`resid_post/layer_13_width_16k_l0_medium`, 16k características). Su función es permitir análisis de interpretabilidad mecanicista directamente en el navegador, sin infraestructura de servidor.

Es relevante porque acerca técnicas de interpretabilidad (lentes, SAEs, análisis de unidades) a un entorno de ejecución web con verificación criptográfica de integridad, lo que facilita la reproducibilidad y la inspección de modelos en contextos educativos o de auditoría ligera. El repositorio ocupa 1,1 GB y se distribuye bajo una licencia mixta por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad sobre Gemma 3 1B (no es un modelo con arquitectura propia) |
| Parametros totales | no disponible (el modelo base es Gemma 3 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (matrices ajustadas y estadísticas; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura de red neuronal propia: son artefactos derivados del modelo Gemma 3 1B. Las R lens y S lens son ajustes propios de drowse sobre las activaciones del modelo; la primera lee hacia qué inclina un vector al modelo a decir, y la segunda qué tokens de entrada parece haber leído. Las unidades consisten en lecturas y contrastes por capa para neuronas y cabezas de atención, vinculadas a esas lentes y a las estadísticas neutrales del paquete principal.

Las lentes se ajustaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`); cada paquete incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto con el corpus exacto y su hash. Los paquetes contienen matrices ajustadas y estadísticas, no texto del corpus. Además, se incluye el SAE Gemma Scope 2 de Google DeepMind para el flujo residual tras la capa 13 (16k características), reempaquetado sin cambios para el navegador. No se documentan datos sobre número de tokens de entrenamiento del modelo base, composición del dataset ni procesos de RLHF/DPO, ya que el objeto del repositorio no es el entrenamiento de Gemma 3 1B.

## Capacidades

- Lectura de inclinaciones de salida mediante la R lens: permite inspeccionar qué tendería a decir el modelo dado un vector de activación.
- Lectura de tokens de entrada mediante la S lens: permite estimar qué tokens de entrada parecen haber sido leídos.
- Análisis de neuronas y cabezas de atención mediante lecturas y contrastes por capa.
- Descomposición de activaciones del flujo residual tras la capa 13 con 16k características del SAE Gemma Scope 2.
- Ejecución en navegador mediante WebGPU a través de drowse.ai.
- Verificación de integridad: el catálogo firmado de drowse.ai fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada archivo.
- No soporta tool calling, function calling, agentes ni generación de texto por sí mismo: es un paquete de análisis, no un modelo de chat.

## Casos de uso

- Auditoría de interpretabilidad en el navegador: un investigador puede cargar el paquete en drowse.ai y examinar las activaciones de Gemma 3 1B sin montar un servidor GPU, útil para revisiones rápidas o docencia.
- Análisis de neuronas y cabezas de atención: las unidades permiten estudiar qué patrones activan componentes concretos del modelo y contrastarlos por capa, apoyando estudios de circuitos.
- Exploración de características del SAE: el SAE de 16k características tras la capa 13 permite descomponer el flujo residual en características interpretables y estudiar su relación con la salida del modelo.
- Docencia y formación en interpretabilidad mecanicista: al ejecutarse en WebGPU, se puede usar en talleres o cursos sin hardware especializado, con artefactos verificados por hash.
- Reproducibilidad de experimentos: el manifiesto con corpus y hash, junto con la fijación a revisión inmutable, permite reproducir exactamente las condiciones de ajuste de las lentes.
- Comparación de lentes R y S: estudiar la relación entre lo que el modelo "quiere decir" y lo que "parece haber leído" en tareas controladas, como análisis de sesgo o de copia de contexto.
- Integración en herramientas de depuración de modelos: desarrolladores de drowse.ai pueden incorporar estos paquetes como complemento opcional del paquete principal para inspeccionar el comportamiento interno de Gemma 3 1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete pesa 1,1 GB en total; el requisito de VRAM depende del modelo base Gemma 3 1B y de la implementación en WebGPU, no de estos artefactos por separado.
- Ejecución prevista en navegador con WebGPU; no se documentan GPU recomendadas ni requisitos mínimos específicos.
- No se dispone de datos de latencia ni throughput.
- Opciones de despliegue: drowse.ai (edición de navegador) y el repositorio drowse en GitHub; no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers.
- Al ser artefactos de análisis y no un modelo generativo, no aplican estimaciones de VRAM para inferencia de texto.

## Comparativa con modelos similares

No disponible: no se conocen paquetes comparables de artefactos de interpretabilidad empaquetados para navegador con las mismas características, y la información proporcionada no incluye alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable para generación, chat ni tool calling; es un paquete de artefactos de interpretabilidad.
- Las lentes y unidades se ajustaron exclusivamente sobre FineWeb-Edu (`sample-10BT`), por lo que su validez fuera de esa distribución no está garantizada.
- El SAE incluido corresponde solo a la capa 13 del flujo residual; no cubre otras capas ni componentes.
- La licencia es mixta por componente (`mixed-artifact-licenses`); es imprescindible revisar `LICENSES.md` antes de cualquier uso, incluido el comercial, y cada componente puede tener restricciones distintas.
- El uso está previsto a través de drowse.ai; la instalación manual fuera de ese catálogo no está soportada y podría romper la verificación de integridad.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas de los artefactos; al derivarse de Gemma 3 1B, podrían heredar sesgos del modelo base, pero no hay datos disponibles.
- Los artefactos contienen matrices y estadísticas, no texto del corpus, pero su interpretación requiere conocimiento técnico de interpretabilidad mecanicista.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-instruments/blob/main/LICENSES.md
- Paquete principal: https://huggingface.co/stdlogits/drowse-web-gemma3-1b
- drowse.ai: https://drowse.ai
- Repositorio drowse en GitHub: https://github.com/stdlogits/drowse
- Repositorio drowse.ai en GitHub: https://github.com/stdlogits/drowse.ai
- Gemma Scope 2 1B IT (Google DeepMind): https://huggingface.co/google/gemma-scope-2-1b-it/tree/b0fa29457c3601df0a70c48a15534c738d7c10e0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
