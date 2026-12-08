# tntlabs/crit-models

## Resumen

`tntlabs/crit-models` es un repositorio de pesos cuantizados a 8 bits en formato MLX del modelo ACE-Step 1.5, desarrollado originalmente por ACE Studio y StepFun bajo licencia MIT. TNTLABS publica esta conversión para permitir la inferencia en dispositivo (on-device) dentro de su aplicación iOS llamada Crit. No se trata, por tanto, de un modelo nuevo, sino de una redistribución optimizada para hardware Apple.

El modelo base ACE-Step es un sistema de generación musical, lo que sitúa a este repositorio en la categoría de modelos generativos de audio y música más que en la de modelos de lenguaje. La conversión a MLX y la cuantización a 8 bits buscan reducir el peso y adaptar el cómputo al framework de Apple Silicon, de modo que la generación musical pueda ejecutarse localmente en un iPhone o iPad sin depender de servidores externos.

La información pública disponible es muy limitada: la model card es escueta, no se detallan parámetros, arquitectura interna ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones. Cualquier evaluación técnica debe remitirse a la documentación del modelo original ACE-Step 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: ACE-Step 1.5, generación musical) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (8-bit), con `manifest.json` en la raíz que referencia la versión activa |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el contexto (generación musical, conversión a MLX), se trata de un modelo generativo de audio orientado a síntesis musical, pero no se especifican detalles como el tipo de red, el número de parámetros ni la composición del dataset de entrenamiento.

Lo único documentado es el proceso de conversión: los pesos originales de ACE-Step 1.5 (MIT) se han cuantizado a 8 bits y convertido al formato MLX para inferencia en dispositivo dentro de la app Crit. Cada versión del modelo se almacena en su propia carpeta y un `manifest.json` en la raíz indica la versión vigente junto con los nombres y tamaños de los ficheros.

## Capacidades

- Generación musical: el modelo base ACE-Step está orientado a la síntesis y generación de audio musical.
- Inferencia on-device: los pesos MLX están pensados para ejecutarse localmente en hardware Apple (iOS).
- Cuantización a 8 bits: reduce el tamaño y los requisitos de memoria frente a los pesos originales.
- Gestión de versiones: el `manifest.json` permite seleccionar la versión activa del modelo.
- No se documentan capacidades de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Generación musical dentro de una app iOS: integrar el modelo en la aplicación Crit para que el usuario cree fragmentos musicales sin conexión, aprovechando la inferencia local en Apple Silicon.
- Prototipado de funciones de audio en dispositivo: usar los pesos MLX para experimentar con generación musical en un iPhone o iPad antes de escalar a un servicio en la nube.
- Aplicaciones creativas offline: herramientas de composición o edición musical que requieran funcionar sin red y con baja latencia.
- Investigación sobre cuantización MLX: servir como referencia para estudiar el impacto de la cuantización a 8 bits en modelos generativos de audio.
- Distribución de modelos para el ecosistema Apple: ejemplo de empaquetado de pesos MLX con manifiesto de versiones para apps nativas.
- Evaluación comparativa del modelo base: emplear esta conversión para medir el rendimiento de ACE-Step 1.5 en hardware de consumo frente a la versión original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: no disponible; al estar cuantizado a 8 bits, el requisito será aproximadamente la mitad que el de los pesos en precisión completa, pero no se especifica el tamaño.
- GPU recomendadas: hardware Apple Silicon (necesario para MLX); no se documentan GPUs NVIDIA.
- GPU de consumo: orientado a dispositivos iOS (iPhone/iPad con chip de la serie A o M); no se indica compatibilidad con GPUs de escritorio.
- Opciones de despliegue: framework MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla arquitectura, parámetros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Dependencia del modelo base: las capacidades y limitaciones reales son las de ACE-Step 1.5; conviene consultar su documentación y su licencia original.
- Restricción de plataforma: los pesos MLX están pensados para hardware Apple; no son directamente utilizables en otros entornos sin conversión.
- Cuantización a 8 bits: puede introducir pérdida de calidad respecto a los pesos originales en precisión completa.
- Sin métricas de calidad: no hay benchmarks ni evaluaciones publicadas que respalden el rendimiento de esta conversión.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y verificar la licencia del modelo base.
- Riesgo de sesgos y alucinaciones: no evaluado en la información disponible; en modelos generativos de audio se traduce en posibles artefactos o resultados alejados de la petición.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tntlabs/crit-models
- Modelo base ACE-Step: https://github.com/ace-step/ACE-Step
