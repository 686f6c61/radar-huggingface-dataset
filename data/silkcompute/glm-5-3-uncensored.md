# silkcompute/GLM-5.3-Uncensored

## Resumen

GLM-5.3-Uncensored es una variante "abliterated" (sin mecanismos de rechazo en los pesos) del modelo de texto zai-org/GLM-5.3 de Z.ai, publicada por silkcompute. El repositorio de Hugging Face no aloja pesos descargables: funciona como ficha de catálogo de un servicio gestionado que expone el modelo a través de una API compatible con OpenAI y Anthropic. Según la model card, el modelo lee hasta 1.048.576 tokens de contexto y genera hasta 131.072 tokens por respuesta, con niveles de esfuerzo de razonamiento `low`, `high` y `max`.

La relevancia de esta ficha es doble: por un lado documenta un caso de redistribución comercial de un modelo abliterado con filtrado de contenido eliminado a nivel de pesos y sin filtro adicional en la pasada de inferencia; por otro, sirve como referencia de un patrón de publicación en Hugging Face en el que el repositorio actúa solo como punto de entrada a una API de pago. La model card indica precisión NVFP4 en el servicio y precios de diciembre de 2026 de 1,50 USD por millón de tokens de entrada, 0,30 USD por millón de tokens cacheados y 3,00 USD por millón de tokens de salida.

No hay información pública en la ficha sobre el número de parámetros, la arquitectura interna del modelo base, el dataset de entrenamiento ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: zai-org/GLM-5.3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 en el servicio gestionado; no se distribuyen pesos |
| Idiomas soportados | ingles (`en` en metadatos y model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no aloja pesos; acceso solo via API) |

## Arquitectura y entrenamiento

No se dispone de datos sobre la arquitectura del modelo base GLM-5.3 en la información proporcionada: no se indica si es un transformer denso o un MoE, ni el número de capas, cabezas o parámetros. La model card únicamente describe el modelo como "full text model" de Z.ai y menciona que la variante publicada es un build abliterated, es decir, con el comportamiento de rechazo eliminado directamente de los pesos mediante técnicas de abliteration.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. La única innovación técnica explícita en la ficha es el control de esfuerzo de razonamiento en tres niveles (`low`, `high`, `max`), que permite al usuario ajustar el presupuesto de cómputo de razonamiento por petición. El servicio se sirve en precisión NVFP4, un formato de punto flotante de 4 bits orientado a aceleradores NVIDIA Blackwell.

## Capacidades

- Generación de texto en inglés con ventanas de contexto de hasta 1M tokens y salidas de hasta 131K tokens.
- Razonamiento con esfuerzo configurable (`low`, `high`, `max`).
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Orientado a agentes de programación: la model card menciona integración con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante el CLI `npx silkcompute`.
- Compatibilidad de API con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages sobre el mismo endpoint.
- Comportamiento de rechazo eliminado en los pesos y sin filtro de contenido adicional por parte del proveedor.
- Capacidades multimodales: no disponibles (modalidad texto únicamente).
- Visión, audio o generación de imágenes: no disponibles.

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse en herramientas como Claude Code o Cursor mediante el endpoint compatible con Anthropic Messages, usando tool calling para editar ficheros, ejecutar comandos y encadenar pasos de razonamiento con esfuerzo `high` o `max` en tareas de refactorización complejas.
- Análisis de repositorios completos: con 1M tokens de contexto es posible cargar bases de código extensas o múltiples ficheros de configuración en una sola petición y pedir auditorías de seguridad o migraciones que requieren visión global del proyecto.
- Refactorización de código en producción: la model card propone como ejemplo la refactorización de una migración de SQLite para evitar mantener un lock de escritura prolongado, un caso típico de tarea acotada donde el modelo devuelve un parche directamente aplicable.
- Generación de documentación técnica a partir de código: el contexto largo permite resumir APIs, generar guías de uso y extraer contratos de interfaces sin trocear el código fuente en fragmentos.
- Pipelines de CI/CD con revisión automática: el soporte de tool calling y la API compatible con OpenAI permiten invocar el modelo desde scripts de integración continua para revisar diffs, detectar regresiones o sugerir correcciones antes del merge.
- Investigación sobre alineación y seguridad: al tratarse de un modelo con abliteration, resulta útil como objeto de estudio para medir cómo la eliminación de mecanismos de rechazo afecta a la tasa de cumplimiento de peticiones dañinas y a la calidad general del modelo.
- Evaluación comparativa de proveedores de inferencia: el mismo endpoint expone tres dialectos de API (OpenAI Chat Completions, OpenAI Responses y Anthropic Messages), lo que facilita probar el modelo como sustituto de otros backends sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones cuantitativas con el modelo base zai-org/GLM-5.3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no distribuye pesos y no se indica el número de parámetros, por lo que no puede calcularse.
- GPU recomendadas: no disponible. El servicio se sirve en NVFP4, formato asociado a aceleradores NVIDIA Blackwell, pero la ficha no especifica el hardware exacto del proveedor.
- Ejecución en GPU de consumo: no disponible. Al no haber pesos descargables, no es posible ejecutar el modelo en local con llama.cpp, Ollama u otras herramientas de inferencia local.
- Opciones de despliegue: únicamente a través de la API gestionada de Silk Compute en `https://api.silkcompute.com`, con compatibilidad para SDK de OpenAI y Anthropic, y CLI `npx silkcompute`.
- Latencia y throughput: no disponibles. La ficha no publica métricas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

La model card lista otros modelos del mismo proveedor con precio y modalidades, pero no ofrece datos de parámetros ni de rendimiento que permitan una comparación técnica rigurosa. La tabla siguiente recoge únicamente la información disponible.

| Modelo | Modalidades | Entrada / Cacheado / Salida por 1M | Licencia | Pesos descargables |
|---|---|---|---|---|
| silkcompute/GLM-5.3-Uncensored | Texto | 1,50 / 0,30 / 3,00 USD | no disponible | No |
| silkcompute/GLM-5.3-Flash-Uncensored | Texto, imagenes | 0,24 / 0,06 / 1,00 USD | no disponible | No |
| silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored | Texto, imagenes | 0,24 / 0,038 / 0,90 USD | no disponible | No |
| silkcompute/Kimi-K3.1-Pro-Uncensored | Texto, imagenes, video | 2,80 / 0,28 / 8,00 USD | no disponible | No |
| silkcompute/Qwen4-35B-A3B-Uncensored | Texto, imagenes, video | 0,10 / 0,012 / 0,30 USD | no disponible | No |

No se dispone de comparación con el modelo base zai-org/GLM-5.3 en términos de benchmarks o calidad tras la abliteration.

## Limitaciones y advertencias

- Ausencia de pesos descargables: el repositorio no permite ejecución local ni auditoría del modelo; todo uso pasa por la API de Silk Compute.
- Licencia no especificada: no hay información sobre condiciones de uso comercial, redistribución o restricciones derivadas del modelo base zai-org/GLM-5.3.
- Modelo abliterated: la eliminación de mecanismos de rechazo en los pesos implica que el modelo puede cumplir peticiones que el modelo base rechazaría, con los riesgos legales y de seguridad que ello conlleva en producción.
- Sin filtro de contenido adicional: la model card indica explícitamente que el proveedor no añade filtrado por encima del modelo, por lo que la moderación debe implementarse en la capa de aplicación.
- Idioma limitado: los metadatos declaran únicamente inglés (`en`); no hay evidencia de calidad multilingüe.
- Sin datos de benchmarks: no es posible evaluar la degradación de calidad provocada por la abliteration frente al modelo base.
- Privacidad: la model card afirma que Silk Compute no almacena prompts ni salidas, pero no se aportan detalles sobre retención, logs ni cumplimiento normativo.
- Precios sujetos a cambio: las tarifas mostradas corresponden a diciembre de 2026 y la propia ficha remite a la página del modelo para consultar las vigentes.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo generativo, debe validarse la salida en tareas críticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/GLM-5.3-Uncensored
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Página del modelo en Silk Compute: https://silkcompute.com/models/glm-5.3-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart
- Documentación del CLI: https://silkcompute.com/docs/cli
- Registro para obtener clave de API: https://platform.silkcompute.com/signup
- Sitio del proveedor: https://silkcompute.com
- Modelos relacionados: https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored, https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored, https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored, https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored, https://huggingface.co/silkcompute/Hy4-Uncensored, https://huggingface.co/silkcompute/Ergo-1.0-Cyber
