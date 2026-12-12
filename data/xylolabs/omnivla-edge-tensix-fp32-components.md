# Xylolabs/omnivla-edge-Tensix-FP32-Components

## Resumen

OmniVLA-Edge para Tenstorrent Tensix es una redistribución de componentes del modelo de navegación robótica NHirose/omnivla-edge, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos de las partes de política (policy) del modelo original: tres ramas EfficientNet con BatchNorm plegado, proyecciones FiLM, el decodificador y las cabezas de salida.

El paquete se distribuye en FP32 dentro de la carpeta `components-fp32/` y ocupa aproximadamente 0,36 GB en disco (0,4 GB el repositorio completo). Incluye un script cargador (`load_components.py`) y un fichero `component.json` que describe los layouts matemáticos y los límites de entrada de cada componente, lo que permite integrar los pesos en un grafo de inferencia propio sobre Tensix sin depender del framework original.

La relevancia es acotada pero concreta: ofrece pesos verificados numéricamente (RMSE normalizado máximo de 2,51e-06 frente a la referencia FP32 en CPU y PCC superior a 0,999999999996) para portar una política VLA de navegación a hardware NPU, un nicho donde escasean los artefactos listos para usar. La licencia es MIT y el idioma declarado es inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política VLA de navegación (OmniVLA-Edge): tres ramas EfficientNet con BatchNorm plegado, proyecciones FiLM, decodificador y cabezas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 (único formato publicado) |
| Idiomas soportados | en |
| Licencia | MIT (el código cargador genérico de Xylolabs usa Apache 2.0) |
| Formato de pesos | safetensors (float32), más `component.json` y `load_components.py` |

## Arquitectura y entrenamiento

El artefacto no entrena nada nuevo: redistribuye componentes del checkpoint NHirose/omnivla-edge, un modelo de visión-lenguaje-acción orientado a navegación robótica. La parte incluida corresponde a la política: tres ramas EfficientNet como extractores visuales con BatchNorm plegado en los pesos convolucionales, proyecciones FiLM para condicionamiento, un decodificador y las cabezas de predicción. El fichero `component.json` documenta los layouts matemáticos y las fronteras de entrada de cada bloque, de modo que el integrador puede reconstruir el grafo sobre Tensix.

No se publican en la información disponible datos sobre volumen de entrenamiento, composición del dataset ni si hubo RLHF o DPO; el modelo original es de robótica y no de chat. La innovación destacable de esta release es ingenieril: el plegado de BatchNorm en las ramas EfficientNet y la verificación numérica contra la referencia FP32 en CPU (RMSE normalizado máximo 2,51e-06 en cnn, 6,32e-07 en film y 0 en el decodificador), lo que garantiza equivalencia funcional tras la conversión de formato.

## Capacidades

- Predicción de acciones de navegación a partir de observaciones visuales, como política VLA para robots móviles.
- Extracción de características visuales mediante tres ramas EfficientNet independientes.
- Condicionamiento de la política mediante proyecciones FiLM.
- Decodificación y cabezas de salida para generar la acción o el comando de navegación.
- Carga directa de pesos en safetensors FP32 para integración en grafos propios sobre Tensix.
- Inspección de layouts y límites de entrada vía `component.json`.
- No incluye capacidades de generación de texto, tool calling, agentes conversacionales ni modo thinking.
- No soporta visión generalista fuera del dominio de navegación para el que fue entrenado.

## Casos de uso

- Navegación de robots móviles en interiores: los componentes de política permiten reconstruir el pipeline de control sobre Tensix para que un robot siga instrucciones de destino a partir de su cámara, con los pesos EfficientNet y el decodificador ya verificados numéricamente.
- Portado a NPU de Tenstorrent: el paquete está pensado para integrarse en grafo propio en Wormhole o Blackhole, evitando la dependencia del framework PyTorch original en producción y aprovechando el formato safetensors FP32.
- Validación de equivalencia en pipelines de despliegue: los valores de RMSE y PCC publicados permiten usar esta release como referencia para comprobar que una conversión posterior (por ejemplo, a BFP o formatos propios de Tensix) no degrada la política.
- Investigación en VLA para robótica: sirve como base para experimentar con el condicionamiento FiLM y las ramas EfficientNet sin tener que reproducir el checkpoint completo.
- Prototipado de sistemas de asistencia a la conducción o logística interna: la política de navegación puede evaluarse en simuladores antes de desplegar en hardware.
- Benchmarking de hardware NPU: al ser un artefacto pequeño (0,36 GB) y con comparación numérica explícita, es útil para medir latencia y throughput de operaciones convolucionales y FiLM en Tensix.
- Educación y reproducción: el cargador `load_components.py` y el `component.json` facilitan entender la estructura interna de una política VLA sin necesidad de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la comparación numérica frente a la referencia FP32 en CPU:

| Componente | RMSE normalizado máximo | PCC mínimo |
|---|---|---|
| cnn | 2,5115232e-06 | > 0,999999999996 |
| film | 6,31850881e-07 | > 0,999999999996 |
| decoder | 0 | > 0,999999999996 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,36 GB solo para los pesos en FP32; el pico real depende de las activaciones del grafo que construya el integrador y no está documentado.
- GPU recomendadas: no aplica directamente, el destino son NPU de Tenstorrent (Wormhole, Blackhole). Para inspección o validación en CPU basta con PyTorch y safetensors.
- Cabe en cualquier GPU consumer con holgura para los pesos, pero el objetivo de despliegue es Tensix, no CUDA.
- Opciones de despliegue: cargador incluido `load_components.py` sobre PyTorch; integración manual en el grafo de Tensix usando `component.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-edge-Tensix-FP32-Components | Componentes de política VLA para Tensix | 0,36 GB (FP32) | no disponible | MIT | Hugging Face |
| NHirose/omnivla-edge | Política VLA original | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros VLA de navegación (p. ej. variantes de OmniVLA) | Política VLA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso conversacional.
- Solo se distribuyen componentes seleccionados de la política; no es un checkpoint completo listo para ejecutar de extremo a extremo sin trabajo de integración.
- El único formato publicado es FP32; no hay versiones cuantizadas ni GGUF.
- El idioma declarado es únicamente inglés.
- Dominio restringido a navegación robótica; el comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación no aplica en el sentido de texto, pero la política puede producir acciones erróneas ante entradas fuera de distribución; no se documentan evaluaciones de robustez.
- No se publican datos sobre sesgos del modelo original.
- Licencia MIT para los pesos, pero el código cargador genérico de Xylolabs es Apache 2.0; conviene revisar `LICENSE`, `NOTICE` y `CODE_LICENSE` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La model card menciona una URL de descarga con el nombre anterior (`omnivla-edge-Tenstorrent-Tensix`); el repositorio fue renombrado el 2026-11-27, así que hay que ajustar rutas en scripts antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-edge-Tensix-FP32-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-edge
- Repositorio OmniVLA (commit referenciado): https://github.com/NHirose/OmniVLA/tree/5182600cb4a9ee07684e17cdd2a6cbafc56b8a68
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas Tensix de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cargador de componentes: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix/blob/main/components-fp32/load_components.py
- Licencia: https://huggingface.co/Xylolabs/omnivla-edge-Tenstorrent-Tensix/blob/main/LICENSE
