# Quimera996/ncm-ruby

## Resumen

ncm-ruby es un modelo experimental de generación de código Ruby entrenado desde cero con la metodología Next-Concept Modeling (NCM), descrita en el artículo arXiv 2610.14162. Lo desarrolla Quimera996 como proyecto independiente, sin vinculación con los autores del paper, y lo publica con licencia Apache 2.0 en Hugging Face (32 descargas y 1 like en el momento de redactar esta ficha). El modelo trabaja en dos niveles: un compresor VQ-VAE congelado que convierte texto Ruby en códigos discretos y un generador de 88,9 millones de parámetros (12 capas, 12 cabezas, 768 dimensiones, RoPE, QK-norm y atención en bloques diagonales) que predice dichos códigos.

El repositorio incluye tres variantes: un generador sin prompt que produce ventanas de 128 tokens de Ruby, un modelo de continuación entrenado para extender un prompt de 128 tokens y M2.1, un ajuste fino del anterior orientado a completar funciones y reparar errores. La ventana efectiva es de 128 tokens BPE del vocabulario propio (8.192 tokens entrenados en Ruby), lo que equivale aproximadamente a 641 códigos a lo largo de 11 niveles predichos.

Su relevancia es estrictamente de investigación: según el propio autor, no está destinado a generar código real, ya que las muestras no se ejecutan correctamente. Aun así, resulta útil como primera instancia pública de NCM entrenado sobre código y como banco de pruebas reproducible con la herramienta ncm-trainer, que se distribuye junto al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling (NCM): generador Transformer autoregresivo sobre códigos discretos de un compresor VQ-VAE congelado |
| Parametros totales | 88,9 M (generador); el compresor VQ-VAE (6 capas, 384 dimensiones, 12 niveles residuales, codebooks de 4.096) está congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens BPE (aproximadamente 641 códigos sobre 11 niveles predichos) |
| Tipos de cuantizacion | no disponible; el autor reporta bf16 en entrenamiento e inferencia |
| Idiomas soportados | Ruby (código); el campo `language` de la model card declara `code` |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (no se especifica safetensors ni GGUF en la información disponible); repo de 1,5 GB |

## Arquitectura y entrenamiento

ncm-ruby sigue el esquema Next-Concept Modeling: un compresor VQ-VAE congelado de 6 capas, 384 dimensiones y 12 niveles residuales, con codebooks de 4.096 entradas por nivel, transforma secuencias de tokens Ruby en una jerarquía de conceptos discretos. Los niveles del compresor se seleccionan manualmente (1, 8, 16, ..., 128) y el generador predice los códigos de 11 niveles, unos 641 códigos por ventana de 128 tokens BPE. El generador tiene 12 capas, 12 cabezas, 768 dimensiones, RoPE, QK-norm y atención en bloques diagonales, y se entrenó con EMA de pesos 0,999 en bf16.

El compresor se entrenó durante 30.000 actualizaciones con 4.096 ventanas por paso en una RTX 5090 (6,3 h). El generador partió de un plan coseno sobre 50.000 actualizaciones con 2.048 ventanas, pero se detuvo en la actualización 15.000 después de unas 23 h en la misma GPU. La variante de continuación recibió 10.000 actualizaciones con 1.024 pares por paso, contexto de 256 y learning rate coseno desde 3e-4 (aproximadamente 25 h en RTX 5090), con la mitad de los prompts recortados a 16-127 tokens. M2.1 es un ajuste fino de 5.000 actualizaciones sobre pares de función (60 %), reparación (25 %) y continuación (15 %), construidos a partir de métodos reales a los que se inducen errores sintéticos (falta de `end`, llaves sin cerrar, nombres intercambiados, locales mal escritos, métodos inexistentes y comillas abiertas).

Los datos de entrenamiento son aproximadamente 2.300 millones de tokens de código Ruby (2.090 millones de entrenamiento), cerca de una cuarta parte de Rails, organizados en unos 18 millones de ventanas de 128 tokens. El conjunto de datos no se publica. No se menciona RLHF, DPO ni técnicas de alineación posteriores al preentrenamiento.

## Capacidades

- Generación de ventanas de 128 tokens de código Ruby sin prompt (variante generador).
- Continuación de un prompt de 128 tokens de Ruby con los 128 tokens siguientes (variante `continuation/`).
- Completado de funciones a partir de un bloque de comentario y la línea `def`.
- Reparación de métodos Ruby a partir de un mensaje de error anotado en un comentario (`# error: <error> (line N)` y `# fixed:`).
- Evaluación de puntuaciones y perplejidad sobre código Ruby (modo *scoring* del framework).
- Salida en Ruby con sintaxis reconocible: definiciones de métodos, condicionales, retornos y estructuras de clase.
- No dispone de tool calling, function calling, modo de razonamiento, multimodalidad, agentes, decodificación especulativa ni capacidades multilingües más allá de Ruby.

## Casos de uso

- Investigación sobre Next-Concept Modeling aplicado a código: el modelo sirve como referencia reproducible para comparar recetas NCM, curvas de perplejidad y estrategias de muestreo sobre un dominio de código real (Ruby), con scripts de entrenamiento y evaluación públicos en ncm-trainer.
- Estudio de la calidad de muestreo y su relación con perplejidad: la model card ofrece una tabla detallada de perplejidad generativa frente a temperatura y top-p (de 53,1 a 15,1), lo que permite analizar el compromiso entre fidelidad y diversidad (distinct 4-grams y palabras duplicadas como "adminadmin") en trabajos de investigación sobre decodificación.
- Análisis de representaciones discretas de código: el compresor VQ-VAE con 12 niveles residuales y codebooks de 4.096 entradas permite estudiar cómo se jerarquizan los conceptos de Ruby, por ejemplo qué estructuras sintácticas aparecen en niveles altos (1, 8) frente a los bajos (128).
- Desarrollo y depuración de frameworks NCM: ncm-ruby actúa como caso de prueba para validar nuevas versiones de ncm-trainer, comprobar la compatibilidad de checkpoints y reproducir los experimentos documentados en `docs/ruby.md`.
- Demostración de pipelines de evaluación de código en Ruby: la integración con MultiPL-E Ruby (HumanEval-rb y MBPP-rb) y el bucle de reparación de M2.1 permiten probar infraestructura de evaluación de generación de código antes de escalar a modelos mayores.
- Experimentos de ajuste fino con datos sintéticos de reparación: el esquema de M2.1 (pares función/reparación/continuación extraídos de métodos reales) puede replicarse o alterarse para estudiar hasta qué punto una señal de reparación mejora la sintaxis de modelos pequeños.

## Benchmarks y rendimiento

Perplejidad generativa del generador (Gen. PPL, menor es mejor). Juez: Ternary Bonsai 2.5 27B con `llama-perplexity` de llama.cpp, contexto 512, 1.000 muestras frente a 1.000 ventanas reales retenidas de Ruby, 128 tokens cada una:

| Muestras | Actualizaciones | Muestreo | Gen. PPL | Distinct 4-grams | Palabra duplicada |
|---|---|---|---|---|---|
| Ruby real (held out) | - | - | 7,12 +- 0,09 | 0,939 | 1 |
| NCM | 10.000 | temp 1,0, top-p off | 53,1 +- 0,8 | - | - |
| NCM | 15.000 | temp 1,0, top-p off | 48,9 +- 0,8 | 0,982 | 115 |
| NCM | 15.000 | temp 0,9, top-p 0,9 | 27,6 +- 0,4 | 0,967 | 127 |
| NCM (recomendado) | 15.000 | temp 0,8, top-p 0,9 | 19,8 +- 0,3 | 0,952 | 154 |
| NCM | 15.000 | temp 0,7, top-p 0,9 | 15,1 +- 0,2 | 0,926 | 183 |

Otros datos de la model card: con el segundo juez (Qwen4-35B-A3B, IQ4_XS), Ruby real obtiene 5,55 y las muestras 43,1, con la misma brecha relativa; la cross-entropy validada con EMA pasa de 2,2173 (10.000 actualizaciones) a 2,0200 (15.000), todavía en descenso.

Continuación sobre ventanas retenidas:

| Modelo | Cross-entropy de continuación | Precisión de token greedy |
|---|---|---|
| Generador (ignora el prompt) | 2,11 | 0,7 % |
| Continuación | 1,60 | 4,5 % |

MultiPL-E Ruby, 20 muestras por problema, completions cortadas con los stop tokens de MultiPL-E y pass@k según Chen et al. (2021):

| Benchmark | Muestreo | pass@1 | pass@10 | Problemas resueltos |
|---|---|---|---|---|
| HumanEval-rb, 161 problemas | temp 0,2 | 0,0 % | 0,0 % | 0 |
| HumanEval-rb | temp 0,8, top-p 0,95 | 0,06 % | 0,62 % | 2 |
| MBPP-rb, 397 problemas | temp 0,2 | 0,01 % | 0,13 % | 1 |
| MBPP-rb | temp 0,8, top-p 0,95 | 0,01 % | 0,13 % | 1 |

Aproximadamente el 85 % de los programas generados no parsean. El autor indica que no existe una publicación oficial de Ruby con la que comparar y que estas cifras no son comparables con las de TinyStories por diferencias de datos y juez.

## Requisitos de hardware

- Generador de 88,9 M de parámetros más el compresor VQ-VAE: el peso total del repositorio es de 1,5 GB, y en bf16 el modelo cabe holgadamente en cualquier GPU de consumo con 8 GB de VRAM o más.
- El autor reporta inferencia en una RTX 4070 en bf16: 1.000 muestras de 128 tokens en 32 segundos, lo que equivale a unos 4.000 tokens por segundo. Esa cifra corresponde al flujo de muestreo completo con ncm-trainer.
- GPU de entrenamiento utilizada: una RTX 5090 por ejecución (6,3 h para el compresor, unas 23 h para el generador y unas 25 h para la continuación).
- No se requieren GPU de centro de datos (A100, H100) ni configuración multi-GPU.
- Opciones de despliegue: no está soportado el formato GGUF, por lo que llama.cpp, Ollama y similares no aplican. La única vía documentada es `ncm-trainer` con los comandos `generate`, `continue` y `ruby-eval repair-loop`; el autor advierte de que el `generate.py` original del paper no se ha probado con estos pesos.

## Comparativa con modelos similares

No hay en la información proporcionada datos de perplejidad o de benchmarks de modelos comparables directamente (otro NCM entrenado desde cero sobre código no consta). Se ofrece una comparación cualitativa con los modelos de código pequeños citados o implicados en la propia evaluación:

| Modelo | Parámetros | Contexto | Rendimiento en Ruby | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncm-ruby (generador, continuación, M2.1) | 88,9 M (generador) | 128 tokens BPE | Gen. PPL 19,8 a temp 0,8/top-p 0,9; pass@1 0,06 % en HumanEval-rb | Apache 2.0 | Checkpoint público en Hugging Face; datos de entrenamiento no publicados |
| Qwen4-35B-A3B (usado como juez) | 35 B totales (A3B, MoE) | no disponible | Usado como juez de perplejidad, no como generador comparado | no disponible en la información | Público (cuantización IQ4_XS vía llama.cpp) |
| Ternary Bonsai 2.5 27B (usado como juez) | 27 B | no disponible | Usado como juez con `llama-perplexity` | no disponible en la información | Público en llama.cpp |
| TinyStories (referencia metodológica) | no disponible | no disponible | No aplicable (texto infantil, no código) | no disponible | no disponible |

Los dos modelos juez no son alternativas funcionales: solo constan como evaluadores en la model card. El autor indica explícitamente que no existe un lanzamiento oficial centrado en Ruby con el que medirse.

## Limitaciones y advertencias

- No produce código ejecutable: el autor lo declara explícitamente ("Not for real code generation"). Cerca del 85 % de los programas generados en HumanEval-rb y MBPP-rb no parsean y el pass@1 no supera el 0,06 %.
- Ventana de contexto muy corta (128 tokens BPE) sin soporte de prompts largos, sistema de chat, plantillas de instrucciones ni tool calling.
- Riesgo de repetición y salida degenerada: con temperatura 0,7 el distinct 4-grams cae por debajo del código real (0,926 frente a 0,939) y las palabras duplicadas suben a 183 de 1.000 muestras; a temperatura 0,8 son 154 de 1.000.
- El generador ignora el prompt en la tarea de continuación (precisión de token greedy del 0,7 %); solo la variante `continuation/` respeta el contexto (4,5 %).
- Solo Ruby: no hay capacidades multilingües y el vocabulario BPE (8.192 tokens) está entrenado exclusivamente en Ruby.
- Sesgos desconocidos: no se documentan sesgos de contenido, ya que el entrenamiento es sobre código; no obstante, el corpus incluye aproximadamente un cuarto de código Rails y no se publica, por lo que la composición exacta y sus sesgos están sin auditar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por la calidad de su salida; la licencia del conjunto de datos de entrenamiento no está documentada porque los datos no se publican.
- Compatibilidad restringida: solo probado con `ncm-trainer`; el código de generación original del paper no está verificado sobre estos archivos.
- Los resultados dependen del juez de perplejidad (Ternary Bonsai 2.5 27B y Qwen4-35B-A3B), por lo que no son directamente comparables con métricas publicadas de otros modelos.
- Proyecto independiente del artículo original: no hay revisión de los autores del paper ni garantía de reproducibilidad más allá de los scripts mencionados.

## Enlaces

- Hugging Face: https://huggingface.co/Quimera996/ncm-ruby
- Artículo Next-Concept Modeling: https://arxiv.org/abs/2610.14162
- Repositorio de entrenamiento y evaluación: https://github.com/Quimera996/ncm-trainer
- Documentación de la receta Ruby: https://github.com/Quimera996/ncm-trainer/blob/main/docs/ruby.md
