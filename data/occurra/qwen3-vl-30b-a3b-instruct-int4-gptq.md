# occurra/Qwen3-VL-30B-A3B-Instruct-int4-GPTQ

## Resumen

occurra/Qwen3-VL-30B-A3B-Instruct-int4-GPTQ es una republicación de los pesos ya cuantizados a 4 bits de Intel/Qwen3-VL-30B-A3B-Instruct-int4-AutoRound, el modelo multimodal Qwen3-VL en su variante MoE de 30B parámetros totales y 3B activos, en versión Instruct. El cambio que introduce este repositorio no está en los pesos (son los mismos ficheros), sino en la configuración: se añade un bloque `quantization_config` de GPTQ en `config.json` para que vLLM pueda cargar el modelo en una GPU Intel.

El modelo subyacente, desarrollado por el equipo Qwen de Alibaba, es un transformer con mezcla de expertos que combina comprensión de imagen y vídeo con generación de texto, razonamiento y código. Su relevancia práctica está en el tamaño: al activar solo ~3B parámetros por token, ofrece un coste de inferencia propio de un modelo pequeño con una calidad asociada a la familia Qwen3-VL de 30B.

Este repositorio concreto tiene 0 descargas y 0 likes, un tamaño de 17,9 GB y licencia Apache 2.0. Es un artefacto de conveniencia para despliegue en hardware Intel con vLLM, no un modelo entrenado de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal visión-lenguaje; clase `qwen3_vl_moe` |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits GPTQ (configuración añadida en `config.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mismos ficheros que el modelo base de Intel) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) para el decodificador de lenguaje, acoplado a un codificador visual para entrada de imágenes y vídeo; la clase de modelo registrada es `qwen3_vl_moe`. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card original de Qwen3-VL, no incluida en la información disponible.

La innovación técnica de este artefacto es puramente de despliegue: los pesos provienen de la cuantización AutoRound de Intel a 4 bits y aquí se acompañan de una `quantization_config` GPTQ para que vLLM los cargue en GPU Intel. No hay reentrenamiento ni calibración nueva por parte de occurra; los ficheros de pesos son idénticos a los del modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y vídeo junto con texto de entrada.
- Comprensión de documentos e imágenes: lectura de capturas, gráficos y documentos visuales (capacidad heredada de Qwen3-VL; no detallada en este repositorio).
- Generación de código y matemáticas: capacidades propias de la familia Qwen3-VL Instruct.
- Modo instruct: respuestas alineadas para uso conversacional, sin modo thinking explícito documentado en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Despliegue en vLLM sobre GPU Intel: capacidad específica que añade este repositorio.

## Casos de uso

- Despliegue en infraestructura Intel con vLLM: el bloque GPTQ en `config.json` permite cargar el modelo en GPU Intel sin modificar los pesos, lo que simplifica la puesta en marcha en clústeres con ese hardware.
- Análisis de documentos escaneados: al ser un modelo visión-lenguaje, puede extraer texto y estructura de facturas o formularios presentados como imagen.
- Descripción y etiquetado de imágenes a escala: el coste por token de un MoE con 3B activos hace viable procesar lotes grandes de imágenes para generar metadatos.
- Asistentes sobre capturas de pantalla: útil para soporte técnico donde el usuario adjunta una captura y espera diagnóstico o instrucciones.
- Prototipado de aplicaciones multimodales: el formato safetensors con cuantización 4 bits reduce los requisitos de memoria frente a los pesos en precisión completa, lo que facilita pruebas en un solo nodo.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de la cuantización AutoRound/GPTQ frente a los pesos originales en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 17,9 GB, pero no debe inferirse de ahí el consumo en inferencia.
- GPU recomendadas: GPU Intel compatibles con vLLM y GPTQ, según el propósito declarado del repositorio; modelos concretos no disponibles.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: vLLM sobre GPU Intel (caso soportado explícitamente). Otros runners (llama.cpp, Ollama, TGI) no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occurra/Qwen3-VL-30B-A3B-Instruct-int4-GPTQ | 30B totales / 3B activos (no verificado) | no disponible | 4 bits GPTQ | Apache 2.0 | Hugging Face, 0 descargas |
| Intel/Qwen3-VL-30B-A3B-Instruct-int4-AutoRound | 30B totales / 3B activos (no verificado) | no disponible | 4 bits AutoRound | Apache 2.0 | Hugging Face |
| Qwen3-VL-30B-A3B-Instruct (original) | 30B totales / 3B activos (no verificado) | no disponible | BF16 (presumiblemente) | Apache 2.0 | Hugging Face |

La diferencia entre las tres variantes es el formato de cuantización y el runner soportado, no la arquitectura ni el entrenamiento. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Los pesos no han sido modificados por occurra; cualquier problema de calidad de la cuantización AutoRound de Intel se hereda tal cual.
- La configuración GPTQ se añade para vLLM en GPU Intel; no se garantiza su funcionamiento en otros backends o GPUs sin verificación previa.
- El recuento de parámetros (30B totales, 3B activos) procede del nombre del modelo y no está verificado.
- No hay información sobre sesgos, tasas de alucinación ni rendimiento multilingüe en la documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base original de Qwen por si hubiera condiciones adicionales.
- Al ser un modelo multimodal, la calidad depende de la resolución y el formato de las imágenes de entrada; no se documentan límites concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/occurra/Qwen3-VL-30B-A3B-Instruct-int4-GPTQ
- Modelo base (Intel, AutoRound 4 bits): https://huggingface.co/Intel/Qwen3-VL-30B-A3B-Instruct-int4-AutoRound
- Revisión del modelo base referenciada: `161b79bf63adc2db5b52ccc707b470b5c4cf2df5`
