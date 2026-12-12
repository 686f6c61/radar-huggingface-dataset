# uisikdag/Uisikdag-Bilge-9B-TurkishAlpaca-MLX-4bit

## Resumen

Uisikdag-Bilge-9B-TurkishAlpaca-MLX-4bit es un ajuste fino del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y publicado por el usuario independiente uisikdag. Se trata de una compilación de terceros que no está aprobada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM. El modelo está especializado en instrucciones en turco y se distribuye en formato MLX de 4 bits para su ejecución en Apple Silicon.

El modelo parte de una arquitectura Qwen3 de aproximadamente 9.000 millones de parámetros (9.031.693.312 según los pesos reales en safetensors) con un tokenizador de 144.000 tokens. Sobre esa base se aplicó un ajuste fino QLoRA con rango 16 y alpha 32 en todas las capas lineales, durante una época y con una tasa de aprendizaje de 2e-4, empleando el conjunto de datos TFLai/Turkish-Alpaca, compuesto por 51.914 ejemplos de instrucciones en turco. Posteriormente, el adaptador se fusionó con los pesos originales en bf16 y el modelo resultante se cuantizó con cuantización afín de MLX a 4 bits con tamaño de grupo 64.

Su relevancia es acotada y muy específica: ofrece una vía práctica para ejecutar un modelo de ~9B en turco sobre ordenadores Mac con 16 GB de RAM, sin necesidad de GPU dedicada. No obstante, el propio autor documenta que el ajuste fino mejoró el seguimiento del formato de instrucción y la parada limpia, pero degradó capacidades del modelo base como la traducción y la aritmética simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base Bilge-9B-base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tokenizador de 144.000 tokens; entrenado con ejemplos de hasta 1.024 tokens) |
| Tipos de cuantizacion | MLX afín de 4 bits, tamaño de grupo 64 (~4,5 bits por peso, ~5 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del base Bilge-9B-base, un transformer denso de aproximadamente 9B parámetros con tokenizador de 144.000 tokens. El proceso de construcción fue en tres fases: primero, un ajuste fino QLoRA sobre el base cuantizado a 4 bits NF4, con rango 16, alpha 32, aplicado a todas las capas lineales, una época, tasa de aprendizaje 2e-4 y cálculo de pérdida únicamente sobre los tokens de respuesta. El conjunto de entrenamiento fue TFLai/Turkish-Alpaca, con 51.914 ejemplos de instrucciones en turco. Segundo, el adaptador LoRA se fusionó con los pesos originales en bf16. Tercero, el modelo fusionado se cuantizó con `mlx_lm.convert` a 4 bits afín con grupo 64.

La pérdida de evaluación sobre 520 ejemplos retenidos descendió de 1,799 en el paso 200 a 1,718 en el paso 3213, con una precisión de tokens de evaluación del 59,6%. No se documenta el uso de RLHF ni DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El formato de prompt es de estilo Alpaca en turco, sin plantilla de chat, con las secciones `### Talimat:` y `### Yanıt:` (y `### Girdi:` opcional para entradas).

## Capacidades

- Generación de texto e instrucciones en turco, con seguimiento del formato Alpaca y parada limpia al finalizar la respuesta.
- Respuestas a instrucciones de tipo listado (por ejemplo, enumerar las tres ciudades más pobladas de Turquía o dar cinco recomendaciones de alimentación saludable).
- Generación de código básico en Python, como funciones de comprobación de primalidad.
- Capacidad limitada de traducción: el autor documenta que el ajuste fino degradó esta habilidad respecto al base.
- Capacidad limitada de aritmética simple: el autor documenta errores en operaciones básicas frente al base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento (etiquetas think).
- Multilingüismo: únicamente turco declarado.

## Casos de uso

- Asistentes de instrucciones en turco sobre Mac: el modelo se ejecuta con `mlx-lm` en Apple Silicon con 16 GB de RAM, lo que permite prototipar asistentes en turco sin GPU dedicada ni servicios en la nube.
- Generación de respuestas breves y estructuradas: adecuado para tareas que requieren listas cortas o respuestas concisas en turco, como resúmenes de recomendaciones o enumeraciones simples.
- Experimentación académica con ajuste fino QLoRA: sirve como ejemplo reproducible de pipeline QLoRA más fusión más cuantización MLX sobre un modelo base turco.
- Evaluación comparativa de cuantización: útil para estudiar el impacto de la cuantización MLX de 4 bits frente al base en tareas de instrucción en turco.
- Generación de código auxiliar en Python: puede emplearse para producir funciones sencillas como borradores que luego se revisan manualmente.
- Docencia y demostraciones locales: permite mostrar el funcionamiento de un modelo de ~9B en turco en entornos sin conectividad ni infraestructura de GPU.
- Pruebas de formato de prompt Alpaca: útil para validar pipelines que dependen del formato `### Talimat / ### Yanıt` y de la parada automática.

## Benchmarks y rendimiento

El autor publica una comparación cualitativa y de perplejidad entre el base en 4 bits y este modelo, ambos con decodificación greedy:

| Metrica | Base 4-bit | Este modelo |
|---|---|---|
| Perplejidad de respuesta, 200 muestras de Turkish-Alpaca (comparación relativa) | 7,34 | 5,00 |
| Sigue el formato `### Talimat / ### Yanıt` y se detiene solo | No (repite hasta el límite) | Sí |
| "Türkiye'nin en kalabalık üç şehrini listele." | Sí (luego repite la respuesta) | Sí: İstanbul, Ankara e İzmir |
| "Sağlıklı beslenme için beş öneri ver." | Sí, consejos largos y explicados | Sí, lista corta de 5 elementos |
| Función Python de comprobación de primos | Sí, bucle hasta √n | Sí, correcta, bucle hasta n |
| Traducir una frase turca al inglés | Sí | No (copia la frase turca) |
| "3 elma + 5 − 2 = ?" | Sí: 6 | No: 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5 GB para los pesos en MLX 4 bits; el autor indica que 16 GB de RAM son suficientes en Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está pensado para chips Apple (M1, M2, M3, M4 y posteriores).
- Compatibilidad con GPU de consumo: no se distribuye en formatos para CUDA (GGUF, GPTQ, AWQ); para NVIDIA habría que reconvertir desde el base o desde el modelo fusionado.
- Opciones de despliegue: `mlx-lm` (versión 0.32 o superior), mediante `mlx_lm.generate` o la API de Python `mlx_lm.load` y `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Recomendación de decodificación: sin penalización de repetición (1,0); una penalización de 1,1 rompe listas numeradas y código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Uisikdag-Bilge-9B-TurkishAlpaca-MLX-4bit | ~9B | No disponible | MLX 4 bits | bilge-community-1.0 | Ajuste fino de terceros sobre Bilge-9B-base, solo turco, solo Apple Silicon |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | bf16 (original) | bilge-community-1.0 | Modelo base oficial de TÜBİTAK BİLGEM; mejor traducción y aritmética según el autor |
| Qwen3 (modelo base de la arquitectura) | Variable | No disponible | Múltiples | No disponible en esta información | Arquitectura de referencia del modelo; no se dispone de comparación de rendimiento |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino degradó capacidades del base: la traducción turco-inglés falla (copia la frase original) y la aritmética simple produce errores (responde 4 en lugar de 6 a "3 elma + 5 − 2").
- Las respuestas tienden a ser cortas porque el conjunto Turkish-Alpaca contiene traducciones automáticas breves de los datos Stanford Alpaca de 2023, y el modelo copió ese estilo.
- Los datos de entrenamiento son traducciones automáticas, por lo que pueden aparecer artefactos de traducción en las respuestas.
- Entrenado únicamente con ejemplos de un solo turno de como máximo 1.024 tokens; no se garantiza buen comportamiento en conversaciones multi-turno ni en contextos largos.
- Riesgo de alucinación y de generar contenido inexacto, sesgado o inventado, como en cualquier modelo de lenguaje.
- Solo soporta turco; no se declara soporte de otros idiomas.
- Las salidas no deben presentarse como declaraciones de TÜBİTAK ni de TÜBİTAK BİLGEM.
- Es una compilación de terceros no aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- La licencia bilge-community-1.0 impone condiciones específicas de uso; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial.
- La decodificación con penalización de repetición superior a 1,0 rompe listas numeradas y código; debe usarse 1,0.
- Solo se distribuye en formato MLX para Apple Silicon; no hay pesos GGUF ni compatibles con CUDA en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uisikdag/Uisikdag-Bilge-9B-TurkishAlpaca-MLX-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
- Licencia Bilge: https://bilge.gov.tr/license
