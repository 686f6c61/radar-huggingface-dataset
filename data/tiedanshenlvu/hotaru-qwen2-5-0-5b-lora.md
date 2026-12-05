# tiedanshenlvu/hotaru-qwen2.5-0.5b-lora

## Resumen

hotaru-qwen2.5-0.5b-lora es un adaptador LoRA de ajuste fino por instrucciones sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario tiedanshenlvu. El objetivo declarado del autor no es mejorar las capacidades del modelo, sino alinear su estilo y formato de respuesta en chino mediante un ajuste fino realizado íntegramente en CPU sobre hardware antiguo (un Intel i5-4570S de cuatro núcleos con 16 GB de RAM y gráfica integrada Intel HD 4600), sin GPU dedicada. El entrenamiento completo consumió 117 minutos.

El adaptador emplea LoRA con rango 16 y alpha 32 sobre los módulos de atención y MLP del transformer, con 8,80 millones de parámetros entrenables (1,75 % del total). Se entrenó con 1.600 ejemplos del dataset alpaca-zh en versión GPT-4 durante 1,5 épocas, partiendo del modelo base de 494 millones de parámetros. El repositorio incluye tanto el adaptador (33,6 MB) como los pesos completos fusionados en fp32 (1,88 GB) dentro de la carpeta `merged/`.

Su relevancia es fundamentalmente práctica y pedagógica: demuestra que es posible ejecutar un pipeline de ajuste fino por instrucciones en CPU con recursos mínimos y publicar el resultado en formato consumible, aunque el propio autor advierte que los cambios observados se limitan a la alineación de estilo y formato, no a una mejora de capacidad. Está pensado para escenarios de despliegue en CPU y para experimentación de bajo coste con modelos pequeños en chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino mediante LoRA |
| Parametros totales | 494 M (modelo base); 8,80 M entrenables en el adaptador (1,75 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en fp32; el modelo base admite cuantizacion estandar de la familia Qwen2.5) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA y pesos fusionados fp32 en `merged/`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5 con 494 millones de parámetros, sobre el que se aplica un ajuste fino LoRA. La configuración LoRA usa rango 16, alpha 32 y dropout 0,05, con adaptadores en los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se ejecutó en fp32 sobre CPU con 4 hilos, 600 pasos, acumulación de gradiente de 4, longitud máxima de secuencia de 384 tokens y tasa de aprendizaje de 1,5e-4, alcanzando 58,8 tokens por segundo (11,7 segundos por paso).

Los datos de entrenamiento proceden de `shibing624/alpaca-zh` en su versión generada con GPT-4 (48.818 ejemplos en total), de los que se tomaron 1.600 para entrenamiento y 32 para validación. La pérdida de validación descendió de 2,68 (inicialización aleatoria del adaptador) a 1,99 al finalizar. No se aplicaron técnicas de RLHF ni DPO; se trata de ajuste supervisado por instrucciones. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en chino e inglés con formato de instrucciones conversacionales (chat template de Qwen2.5).
- Alineación de estilo y formato: el ajuste consigue respuestas más concisas y con formato de lista en tareas de instrucción simple.
- Respuesta a instrucciones generales básicas: explicaciones breves, reescritura de frases, listados y traducción simple chino-inglés.
- Soporte de plantilla de chat con roles (`user`/`assistant`) heredado del modelo base.
- Ejecución en CPU sin GPU dedicada, con pesos disponibles en fp32 y adaptador ligero.
- Capacidad de fusión del adaptador con el modelo base para obtener un modelo autónomo (`merge_and_unload`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode) en la información disponible.

## Casos de uso

- Ajuste fino educativo en CPU: sirve como ejemplo reproducible de un pipeline completo de LoRA sobre un modelo pequeño, útil para quienes quieren entender el flujo sin acceso a GPU. El repositorio incluye scripts de entrenamiento, fusión, chat y servidor compatible con OpenAI.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con pesos fp32 de 1,88 GB, puede integrarse en servicios ligeros de generación de texto en máquinas de bajos recursos.
- Prototipado rápido de asistentes conversacionales en chino: el adaptador alinea el formato de respuesta, lo que facilita pruebas de interfaz y flujo conversacional antes de invertir en modelos mayores.
- Generación de respuestas breves y estructuradas: tareas como resúmenes de una frase, listas de recomendaciones o reescritura de frases se benefician del formato alineado observado en las comparaciones del autor.
- Traducción simple chino-inglés de frases cortas: el ajuste mejora el formato de salida de traducción en los ejemplos documentados, aunque sin garantías de calidad en textos largos.
- Base para ajustes de dominio: el autor señala que sustituir el dataset general por datos de un dominio estrecho (unos cientos de ejemplos) es la vía de mayor relación coste-beneficio para obtener mejoras perceptibles.
- Experimentación con RAG de bajo coste: el repositorio incluye scripts de RAG offline, aunque el autor advierte que la capacidad de fundamentación del modelo de 0,5B es débil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente comparaciones cualitativas con decodificación greedy sobre cinco prompts, entre el modelo base y el ajustado:

| # | Tarea | Modelo base | Modelo ajustado |
|---|---|---|---|
| 1 | Explicar machine learning en una frase | Respuesta correcta y algo más elaborada | Respuesta correcta y más concisa |
| 2 | Acortar una frase | Correcto | Correcto (sin cambios) |
| 3 | Tres beneficios de madrugar | Lista correcta | Lista correcta con variación léxica menor |
| 4 | Explicar LoRA en dos frases | Respuesta desviada | Respuesta aproximada pero coherente con el tema |
| 5 | Traducir "今天心情不错" | Traducción con formato mixto | Traducción con formato más limpio |

El autor concluye que la mejora se concentra en los casos 4 y 5 (formato y coherencia temática), mientras que el resto se mantiene prácticamente igual.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario objetivo; el modelo se ejecuta en CPU. En fp32 los pesos fusionados ocupan 1,88 GB de memoria del sistema.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 2-3 GB de VRAM podría alojar los pesos fp32, aunque el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, por tamaño (0,5B), aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: transformers con PEFT (adaptador) o transformers con pesos fusionados; el repositorio incluye un servidor compatible con la API de OpenAI y scripts de RAG offline.
- Latencia y throughput: durante el entrenamiento en CPU se midieron 58,8 tokens por segundo con 4 hilos en un i5-4570S; no se documentan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hotaru-qwen2.5-0.5b-lora | 494 M (8,80 M entrenables) | no disponible | Apache-2.0 | Adaptador LoRA sobre Qwen2.5-0.5B-Instruct, ajustado en CPU con alpaca-zh |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en la informacion proporcionada | Apache-2.0 | Modelo base sin ajuste; referencia directa de comparación |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en la informacion proporcionada | Apache-2.0 | Alternativa de mayor tamaño de la misma familia, citada por el autor como opción de mejora |
| Otros adaptadores LoRA sobre Qwen2.5-0.5B | ~0,5 B | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Capacidad limitada por tamaño: con 0,5B de parámetros y 1.600 ejemplos de entrenamiento, el ajuste consigue alineación de estilo, no mejora de razonamiento ni de conocimiento factual.
- Fundamento débil en RAG: el autor advierte que el modelo tiende a componer respuestas a partir de contenido adyacente y que la información de posición debe verificarse manualmente.
- Riesgo de alucinación: inherente a modelos pequeños; no se documentan mitigaciones específicas.
- Especificidad del adaptador: solo es compatible con `Qwen/Qwen2.5-0.5B-Instruct`; cambiar de base requiere reentrenar.
- Idiomas: soporte declarado de chino e inglés; no se garantiza calidad en otros idiomas.
- Licencia: Apache-2.0 tanto para el adaptador como para el modelo base, lo que permite uso comercial, aunque no se documentan garantías ni condiciones adicionales.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en producción.
- Datos de benchmarks: no hay evaluaciones estandarizadas publicadas, por lo que las comparaciones se basan en cinco prompts cualitativos.

## Enlaces

- Hugging Face: https://huggingface.co/tiedanshenlvu/hotaru-qwen2.5-0.5b-lora
- Repositorio GitHub con scripts de entrenamiento, fusión, chat, servidor compatible con OpenAI y RAG offline: https://github.com/tiedanshenlvu2005/hotaru-local-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/shibing624/alpaca-zh
