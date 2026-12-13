# qingblue/qb-spatial-pipe

## Resumen

qb-spatial-pipe (QingBlue Spatial-IR v1.0) es una biblioteca nativa en Rust distribuida como cdylib de menos de 350 KB, desarrollada por la organizacion QingBlue. No se trata de un modelo de lenguaje, sino de un microkernel geometrico orientado a agentes de IA: inspecciona mallas 2-variedades estancas, valida colisiones volumetricas tolerantes a fallos de sellado y rasteriza planos mediante un algoritmo SSAO-lite por software en cuatro vistas, sin necesidad de GPU.

Su propuesta diferencial es la ausencia total de dependencias externas y el uso de un formato intermedio denominado Spatial-IR con restricciones gramaticales, pensado para que un agente pueda emitir operaciones geometricas estructuradas y verificables en lugar de codigo libre. Esto reduce la superficie de error en pipelines de generacion y validacion de geometria 3D.

La relevancia actual del proyecto radica en su enfoque zero-GPU: permite ejecutar tareas de inspeccion y previsualizacion geometrica en entornos sin acelerador, como CI/CD, funciones serverless o dispositivos embebidos. No obstante, la informacion publica disponible es muy limitada: la model card no aporta especificaciones de rendimiento, benchmarks ni detalles de implementacion mas alla de la descripcion funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Microkernel en Rust con formato intermedio Spatial-IR restringido por gramatica; no es un modelo neuronal |
| Parametros totales | no disponible (no es un modelo con parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; se distribuye como cdylib de Rust de menos de 350 KB |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo entrenado con datos textuales. La arquitectura descrita es un microkernel escrito en Rust puro, sin dependencias, que expone una libreria dinamica (cdylib) de menos de 350 KB. El componente central es Spatial-IR, un formato intermedio con gramatica restringida que un agente de IA debe respetar al emitir instrucciones geometricas, lo que actua como capa de validacion sintactica.

Las funciones declaradas incluyen inspeccion de mallas 2-variedades estancas (watertight), linting de colisiones volumetricas tolerante a fallos de sellado y rasterizacion de planos mediante SSAO-lite por software con cuatro vistas y ejecucion branchless. No se dispone de informacion sobre datos de entrenamiento, procesos de RLHF/DPO ni innovaciones adicionales, ya que el artefacto no es un modelo de aprendizaje automatico.

## Capacidades

- Inspeccion de mallas 3D: verificacion de que una malla es una 2-variedad estanca (watertight), util para validar geometria antes de impresion o simulacion.
- Linting de colisiones volumetricas: deteccion de solapamientos con tolerancia a imperfecciones de sellado en los modelos.
- Rasterizacion SSAO-lite por software: generacion de previsualizaciones con oclusion ambiental aproximada en cuatro vistas, sin GPU.
- Formato Spatial-IR restringido por gramatica: permite que agentes de IA emitan operaciones geometricas estructuradas y validables.
- Ejecucion zero-GPU: apto para entornos sin acelerador grafico.
- Distribucion como cdylib de Rust: integrable en aplicaciones nativas y pipelines existentes.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Validacion de geometria en pipelines de impresion 3D: el microkernel comprueba que la malla es watertight antes de enviarla a fabricacion, evitando errores de laminado por superficies abiertas.
- Linting de colisiones en ensamblajes CAD: detecta solapamientos volumetricos entre piezas con tolerancia a fallos de sellado, adecuado para revisiones automatizadas en entornos de diseno mecanico.
- Previsualizacion sin GPU en servidores CI/CD: la rasterizacion SSAO-lite por software permite generar vistas de planos en runners sin acelerador grafico.
- Herramienta para agentes de IA generativos de geometria: el formato Spatial-IR con gramatica restringida permite que un LLM emita operaciones validables y el microkernel las ejecute y verifique.
- Inspeccion de activos en dispositivos embebidos: el tamano inferior a 350 KB y la ausencia de dependencias facilitan su integracion en sistemas con recursos limitados.
- Automatizacion de control de calidad en catalogos 3D: validacion masiva de mallas y deteccion de defectos geometricos en lotes de activos.
- Funciones serverless de validacion geometrica: el bajo peso del cdylib reduce el tiempo de arranque en entornos de computo efimero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el componente funciona sin GPU.
- GPU recomendadas: no aplica; el diseno es explicitamente zero-GPU.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: integracion como cdylib de Rust en aplicaciones nativas; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye alternativas comparables en la categoria de microkernels geometricos para agentes de IA.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no incluye especificaciones de rendimiento, benchmarks ni documentacion de la API.
- El repositorio de Hugging Face registra cero descargas y cero likes, lo que impide inferir validacion por parte de la comunidad.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto, ya que no es un modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia y el mantenimiento del proyecto antes de integrarlo en produccion.
- No se documentan garantias de precision numerica ni limites de tamano de malla soportados.
- La fecha de creacion indicada (2026-12-13) es posterior a la fecha actual de referencia, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue/qb-spatial-pipe
- Repositorio GitHub: https://github.com/qingblue-ai/qb-spatial-pipe
- Sitio web: https://qing.blue
