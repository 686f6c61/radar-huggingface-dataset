# WackyGameStudio/Raon-1-nano-NPU2

## Resumen

Raon-1-nano-NPU2 es un checkpoint cuantizado en formato Q4NX del modelo KRAFTON/Raon-1-nano (3.1B parámetros), empaquetado específicamente para su ejecución sobre la NPU AMD Ryzen AI XDNA 2 (identificada como npu2) mediante la extensión FastFlowLM `Raon-1-nano-npu`. Lo publica WackyGameStudio, no el autor del modelo original, por lo que se trata de una distribución derivada orientada al despliegue en hardware con acelerador neuronal integrado, no de un modelo entrenado desde cero.

El interés de esta ficha reside en que ejemplifica una tendencia práctica: tomar un modelo base de tamaño pequeño-medio y distribuirlo pre-cuantizado y preconfigurado para un backend de inferencia concreto (en este caso, FastFlowLM sobre NPU XDNA 2 en Windows), de modo que el usuario pueda descargar y servir el modelo con un único comando sin gestionar conversiones de pesos ni toolchains de compilación.

La información pública disponible es muy limitada: la model card del autor se reduce a instrucciones de descarga y arranque del servidor compatible con OpenAI, sin detallar arquitectura, datos de entrenamiento, benchmarks ni idiomas. Todo lo que no figure en esa documentación se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Raon-1-nano; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | 3.1B (segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens (valor usado en el ejemplo de arranque del servidor: `-CtxLen 65536`) |
| Tipos de cuantizacion | Q4NX (cuantizacion de 4 bits empaquetada para FastFlowLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (checkpoint pre-cuantizado para FastFlowLM / NPU2); repo de 3.4 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano en la documentación proporcionada: no se especifica si es un transformer denso, un modelo con mezcla de expertos, un híbrido SSM/attention ni ninguna innovación de atención. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias.

Lo único verificable es el proceso de empaquetado: el checkpoint original se ha convertido a formato Q4NX (cuantización de 4 bits) y se ha integrado en una extensión de FastFlowLM para la NPU AMD XDNA 2, con un servidor compatible con la API de OpenAI arrancable mediante scripts de PowerShell (`run_server.ps1`) y descarga de pesos vía `flm.exe --model-extension`. El parámetro `-GameMode` sugiere un modo de ejecución optimizado para cargas interactivas de baja latencia, aunque su comportamiento exacto no está documentado.

## Capacidades

- Generación de texto conversacional en un servidor compatible con la API de OpenAI (endpoint estándar de chat completions), lo que permite integrarlo con clientes y frameworks existentes.
- Contexto de hasta 65 536 tokens configurable en el arranque del servidor.
- Ejecución en NPU AMD Ryzen AI XDNA 2 mediante FastFlowLM, con descarga y servicio en un solo paso.
- Razonamiento, código, matemáticas, tool calling, capacidades de agente, multilingüismo, visión o audio: no disponible (no documentado en la información proporcionada).

## Casos de uso

- Asistente local en portátiles con Ryzen AI: el modelo se sirve sobre la NPU XDNA 2, liberando la GPU y la CPU para otras tareas; adecuado para asistentes de escritorio siempre activos en Windows con bajo consumo energético.
- Chat de documentación técnica con contexto largo: con 65 536 tokens de ventana, permite cargar manuales extensos o bases de código medianas en una sola sesión sin trocear.
- Integración en pipelines existentes vía API OpenAI: al exponer un servidor compatible, se puede conectar a frameworks de orquestación (LangChain, LlamaIndex) sin cambios de código, sustituyendo solo la URL base.
- Prototipado rápido en hardware de consumo: al ser un checkpoint pre-cuantizado y preconfigurado, reduce el tiempo de puesta en marcha de horas (conversión, compilación) a minutos con los scripts incluidos.
- Procesamiento por lotes de texto en local con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, los datos no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Modo juego/interactivo: el flag `-GameMode` del servidor apunta a cargas de baja latencia, útil para NPCs con diálogo generado o herramientas de asistencia en tiempo real dentro de aplicaciones ligeras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: AMD Ryzen AI con XDNA 2 (npu2); es un requisito explícito del empaquetado.
- Sistema operativo: Windows x64 (el bundle distribuido es `raon1-nano-npu-v2.0.0-win-x64-npu2.zip`).
- Software: `flm.exe` versión 1.0.14 o superior y la extensión `Raon-1-nano-npu` v2.0.0.
- Tamaño en disco: aproximadamente 3.4 GB para el repositorio de pesos en Q4NX.
- VRAM/RAM dedicada: no disponible; al ejecutarse sobre NPU, la memoria utilizada es la compartida del sistema, pero no se documenta el consumo exacto.
- GPU: no requerida (el backend objetivo es la NPU); no se documenta soporte para CUDA, ROCm, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-NPU2 | 3.1B | 65 536 | NPU AMD XDNA 2 (FastFlowLM) | Apache 2.0 | Hugging Face (repo de 3.4 GB) |
| KRAFTON/Raon-1-nano | 3.1B | no disponible | GPU/CPU genérico | Apache 2.0 (segun el derivado) | Hugging Face |
| Alternativas de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128 000 (Qwen2.5) / 131 072 (Llama 3.2) | GPU/CPU (vLLM, llama.cpp, Ollama) | licencias propias | Hugging Face |

La comparación con modelos de ~3B de otros fabricantes es aproximada: no se dispone de datos de rendimiento del modelo base ni del checkpoint cuantizado, por lo que no es posible establecer una comparación cuantitativa fiable. La diferencia principal frente a esos modelos es el empaquetado específico para NPU y el formato Q4NX, no las capacidades del modelo en sí.

## Limitaciones y advertencias

- La información pública es mínima: no hay model card técnica, benchmarks, idiomas ni detalles de entrenamiento, lo que impide evaluar calidad y sesgos con rigor.
- Es un derivado no oficial: lo publica WackyGameStudio, no KRAFTON; la responsabilidad sobre el comportamiento del modelo recae en el empaquetador.
- La cuantización Q4NX a 4 bits puede degradar la calidad respecto al checkpoint original en tareas sensibles (matemáticas, código, razonamiento largo); no se documenta la pérdida medida.
- Dependencia de hardware muy específica: requiere NPU AMD XDNA 2 y Windows; no es portable a GPU NVIDIA, macOS o Linux sin trabajo adicional.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; no se documentan mitigaciones.
- Sesgos: no disponibles; al no documentarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de género, idioma o dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base original mantiene esa misma licencia y que la extensión FastFlowLM tiene términos compatibles.
- Compatibilidad de versiones: requiere `flm.exe` 1.0.14+ y la extensión v2.0.0; versiones distintas pueden romper el arranque del servidor.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Bundle de la extensión (referenciado en la model card): GitHub Releases de `raon1-nano-npu-v2.0.0-win-x64-npu2.zip` (URL exacta no disponible en la información proporcionada)
- FastFlowLM: no disponible en la información proporcionada
- Paper, blog o demo: no disponible
