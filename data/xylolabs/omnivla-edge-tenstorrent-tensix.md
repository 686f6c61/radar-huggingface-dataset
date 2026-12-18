# Xylolabs/omnivla-edge-Tenstorrent-Tensix

## Resumen

OmniVLA-Edge for Tenstorrent Tensix es un paquete de componentes de política (policy components) extraídos de NHirose/omnivla-edge, un modelo de visión-lenguaje-acción (VLA) orientado a navegación robótica, adaptados por Xylolabs para su despliegue en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de pesos seleccionados del modelo original (tres ramas EfficientNet con BatchNorm plegado, proyecciones FiLM y el decodificador con sus cabezas) empaquetados en FP32 dentro de la carpeta `components-fp32/`.

La relevancia de esta publicación es de infraestructura: permite ejecutar la política de navegación de OmniVLA-Edge sobre aceleradores Tensix sin depender de GPU, manteniendo una fidelidad numérica muy alta respecto a la referencia FP32 en CPU (RMSE normalizado máximo de 2,51e-06 en la CNN, 6,32e-07 en FiLM y 0 en el decodificador, con PCC mínimo superior a 0,999999999996). El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT, con el código genérico del cargador de Xylolabs bajo Apache 2.0.

Al ser un paquete de componentes y no un checkpoint completo, no dispone de tokenizador, ventana de contexto ni capacidades de generación de texto: su función es exclusivamente la inferencia de la política de navegación en el pipeline robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy VLA basada en tres ramas EfficientNet (con BatchNorm plegado), proyecciones FiLM y decodificador con cabezas; empaquetado como componentes para NPU Tensix |
| Parametros totales | no disponible (el repo pesa 0,4 GB en FP32; el recuento de parámetros no se publica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con contexto textual) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en FP32) |
| Idiomas soportados | en (etiqueta declarada en el repo) |
| Licencia | MIT (checkpoint upstream); código del cargador Apache 2.0 |
| Formato de pesos | safetensors (FP32, carpeta `components-fp32/`), más `component.json` con layouts e interfaces de entrada y `load_components.py` |

## Arquitectura y entrenamiento

El paquete contiene componentes seleccionados del modelo base NHirose/omnivla-edge: tres ramas EfficientNet con BatchNorm plegado en los pesos convolucionales, proyecciones FiLM para condicionamiento de características y el decodificador junto con sus cabezas de salida. El archivo `component.json` documenta los layouts matemáticos y las fronteras de entrada de cada componente. Los pesos se han preparado específicamente para NPUs Tensix (Wormhole, Blackhole) y se validan numéricamente contra la referencia FP32 en CPU, con errores máximos normalizados del orden de 1e-6 y correlación de Pearson por encima de 0,999999999996.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada: no se indican número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal, dado que la política no es un transformer autoregresivo de texto.

## Capacidades

- Inferencia de política de navegación robótica a partir de observaciones visuales, mediante las ramas EfficientNet y el decodificador.
- Condicionamiento de características mediante proyecciones FiLM (por ejemplo, para integrar instrucciones o contexto de tarea en la representación visual).
- Ejecución sobre NPUs Tensix de Tenstorrent (Wormhole y Blackhole) con fidelidad numérica FP32 respecto a la referencia en CPU.
- Carga e inspección individual de componentes mediante `safetensors` y el script `load_components.py`.
- No soporta generación de texto, tool calling, agentes multi-paso, matemáticas ni capacidades multilingües: es un componente de política, no un LLM.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada/salida de audio.

## Casos de uso

- Navegación autónoma en robots móviles sobre hardware Tenstorrent: el paquete permite desplegar la política OmniVLA-Edge en NPUs Wormhole o Blackhole, evitando GPU en la plataforma embarcada y manteniendo la fidelidad numérica del modelo original.
- Integración en pipelines de robótica existentes: los componentes se cargan con `safetensors` y el loader incluido, de modo que pueden insertarse en un bucle de control que alimente observaciones visuales y reciba acciones del decodificador.
- Validación y auditoría de pesos: `component.json` y las métricas de comparación numérica permiten verificar que la conversión a Tensix no introduce degradación apreciable antes de desplegar en producción.
- Investigación en VLA sobre aceleradores alternativos: sirve como referencia para estudiar el portado de políticas de navegación a NPUs Tensix y comparar latencias frente a GPU o CPU.
- Prototipado de robots de bajo consumo: al ejecutarse en NPUs de bajo perfil térmico, es adecuado para plataformas embarcadas con restricciones de energía donde no cabe una GPU dedicada.
- Evaluación comparativa de cuantización y formatos: al distribuirse en FP32 con métricas de referencia, actúa como baseline para futuras versiones cuantizadas (BFP, GPTQ) del mismo pipeline Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica proporcionada es la comparación numérica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado máximo | PCC mínimo |
|---|---|---|
| CNN (tres ramas EfficientNet) | 2,5115232e-06 | > 0,999999999996 |
| FiLM | 6,31850881e-07 | > 0,999999999996 |
| Decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,4 GB en FP32; la carpeta `components-fp32/` pesa 0,36 GB, por lo que la huella de memoria es inferior a 1 GB.
- GPU recomendadas: no aplica como requisito principal; el destino son NPUs Tenstorrent Tensix (Wormhole y Blackhole). Para inspección o ejecución en CPU basta con PyTorch y `safetensors`.
- Cabe en cualquier GPU consumer (por ejemplo, RTX 4090) y en CPU convencional, dado el tamaño reducido del paquete.
- Opciones de despliegue: carga directa con `safetensors` y el script `load_components.py` incluido; descarga con `hf download Xylolabs/omnivla-edge-Tenstorrent-Tensix --include "components-fp32/*"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tenstorrent-Tensix | Componentes de política VLA para NPU Tensix | no disponible (0,4 GB en FP32) | no aplica | MIT (cargador Apache 2.0) | Hugging Face |
| NHirose/omnivla-edge | Modelo VLA base de navegación | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| Otros VLA de navegación (p. ej. familia OmniVLA) | Políticas VLA para robótica | no disponible | no disponible | no disponible | Repositorio GitHub de OmniVLA |

No se dispone de datos suficientes para comparar rendimiento, parámetros o contexto con alternativas concretas; la comparativa se limita a la relación con el modelo base y el proyecto OmniVLA del que deriva.

## Limitaciones y advertencias

- Es un paquete de componentes parciales, no un modelo completo: requiere el pipeline de inferencia de OmniVLA-Edge para funcionar y no incluye tokenizador ni cabezas de lenguaje.
- Solo se distribuyen pesos en FP32; no hay versiones cuantizadas disponibles en este repositorio.
- El idioma declarado es inglés (`en`); no se documenta soporte multilingüe.
- Al ser una política de navegación, no debe esperarse razonamiento textual, generación de código ni tool calling.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe riesgo de decisiones erróneas de navegación inherente a cualquier política VLA; se recomienda validación en entornos simulados antes de desplegar en robot real.
- Licencia MIT para el checkpoint upstream, con aviso de copyright incluido en `LICENSE`; el código genérico del cargador de Xylolabs usa Apache 2.0 (`CODE_LICENSE`). Verificar obligaciones de atribución al redistribuir.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio fue renombrado el 2026-11-27 desde `omnivla-edge-Tenstorrent-Tensix-FP32-Components`; enlaces antiguos pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Repositorio OmniVLA (commit citado): https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
- Repositorio de herramientas Tensix de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
