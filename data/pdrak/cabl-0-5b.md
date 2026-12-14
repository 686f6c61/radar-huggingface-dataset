# pdrak/CABL-0.5B

## Resumen

CABL-0.5B es un modelo de lenguaje especializado en generación de código CAD y descripciones B-Rep (Boundary Representation) a partir de texto, desarrollado por el usuario pdrak y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen2.5-0.5B, orientado a tareas de diseño asistido por ordenador en el ámbito de la arquitectura, la ingeniería y la construcción (AEC).

El modelo emplea una arquitectura transformer decoder-only heredada de Qwen2.5-0.5B, con 0,5 mil millones de parámetros, y está entrenado para generar código en lenguajes específicos de dominio (DSL) relacionados con CAD, incluyendo CadQuery y OpenCascade. Su relevancia radica en la combinación de un modelo pequeño (desplegable en hardware de consumo) con una especialización vertical en generación de geometría y representaciones B-Rep.

La ficha se basa exclusivamente en la información disponible en Hugging Face. La model card no incluye detalles sobre datos de entrenamiento, benchmarks ni hiperparámetros, por lo que varios apartados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de Qwen/Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (500M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato estándar de transformers; no confirmado explícitamente) |

## Arquitectura y entrenamiento

CABL-0.5B es un fine-tuning directo de Qwen/Qwen2.5-0.5B, un modelo transformer decoder-only de 0,5 mil millones de parámetros. La relación con el modelo base se declara como "finetune" en los metadatos. La arquitectura subyacente es la de Qwen2.5-0.5B, que emplea atención completa estándar, RoPE (Rotary Position Embeddings) y SwiGLU en las capas feed-forward.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Los tags del modelo indican que el entrenamiento se orientó a tareas de text-to-3D, CAD, B-Rep, arquitectura, DSL, OpenCascade, CadQuery y AEC, lo que sugiere un corpus de pares texto-código CAD y representaciones geométricas, pero no se especifican detalles.

## Capacidades

- Generación de texto en inglés orientada a dominios técnicos de CAD y arquitectura.
- Generación de código en DSL de CAD, con menciones explícitas a CadQuery y OpenCascade.
- Generación de representaciones B-Rep (Boundary Representation) a partir de descripciones textuales.
- Tareas de text-to-3D en el contexto de modelado paramétrico y geométrico.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación automática de scripts de CadQuery: el modelo puede convertir descripciones textuales de piezas o componentes en código CadQuery ejecutable, adecuado para prototipado rápido en entornos de diseño paramétrico.
- Asistencia en modelado B-Rep: dado un enunciado en lenguaje natural, el modelo genera representaciones B-Rep que pueden integrarse en pipelines de OpenCascade para su validación geométrica.
- Automatización de documentación técnica AEC: el modelo puede generar descripciones estructuradas de elementos arquitectónicos a partir de especificaciones textuales, útil en flujos de trabajo de ingeniería y construcción.
- Prototipado de piezas en entornos educativos: al ser un modelo de 0,5B, puede ejecutarse en hardware de consumo y servir como asistente de aprendizaje en cursos de CAD y diseño paramétrico.
- Integración en pipelines de generación de código CAD: el modelo puede actuar como componente de un sistema mayor que valide y ejecute el código generado contra OpenCascade para comprobar la validez geométrica.
- Generación de variantes de diseño: a partir de una descripción base, el modelo puede producir variaciones de código CAD modificando parámetros, útil para exploración de diseños en fases tempranas.
- Asistente de consulta técnica en inglés: el modelo puede responder preguntas sobre sintaxis de CadQuery y conceptos de B-Rep, aunque con las limitaciones propias de un modelo de 0,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 (0,5B parámetros), y menos de 1 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es adecuado para GPUs de consumo como RTX 3060, RTX 4060 o superiores. También puede ejecutarse en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente llama.cpp, Ollama o vLLM si se generan los formatos correspondientes (no confirmado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| CABL-0.5B | 0,5B | No disponible | Apache 2.0 | CAD / B-Rep / AEC |
| Qwen2.5-0.5B (base) | 0,5B | 32K (según documentación de Qwen) | Apache 2.0 | Propósito general |
| Qwen2.5-Coder-0.5B | 0,5B | 32K (según documentación de Qwen) | Apache 2.0 | Código general |

No se dispone de benchmarks comparativos publicados para CABL-0.5B. La comparación se limita a parámetros, licencia y especialización declarada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tuning de Qwen2.5-0.5B, hereda los sesgos del modelo base, no documentados en la model card.
- Riesgo de alucinación: elevado en un modelo de 0,5B, especialmente en generación de código CAD que debe ser validado geométricamente antes de su uso.
- Limitaciones de contexto o idioma: el modelo solo declara inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. No hay benchmarks ni documentación de entrenamiento. El código CAD generado debe validarse con OpenCascade o CadQuery antes de usarse en producción. El pipeline declarado es text-generation, pero las capacidades de generación de código CAD no están verificadas por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/pdrak/CABL-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
