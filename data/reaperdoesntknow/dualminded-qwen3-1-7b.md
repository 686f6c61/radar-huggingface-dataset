# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de generacion de texto de 1.700 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) a partir de Qwen3-1.7B. Su propuesta central es un bucle cognitivo de tres fases —exploracion libre, autocritica adversarial y sintesis final— implementado sobre los mismos pesos mediante generacion condicionada por rol, sin parametros adicionales ni enrutamiento. El modelo se entrena con trazas de razonamiento de Opus 4.6 y con destilacion multi-profesor desde Qwen3-30B-A3B en sus variantes Instruct, Thinking y Coder.

La relevancia del modelo esta en su enfoque metodologico: destilacion ponderada por prueba, refinamiento mediante "Discrepancy Calculus" y destilacion topologica con ventaneo guiado por topologia. El autor publica la base teorica en dos papers con DOI. Para desarrolladores, ofrece un modelo pequeno (2.031.739.904 parametros reales en safetensors, repo de 4,1 GB) con licencia Apache 2.0, orientado a despliegue en el borde y a tareas de razonamiento estructurado con autoverificacion.

La ventana de contexto entrenada es de 2048 tokens, y el modelo solo declara soporte para ingles. Es, por tanto, una pieza de investigacion aplicada mas que un modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con generacion condicionada por rol en tres fases |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF); BF16 en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso. La innovacion no reside en la arquitectura de red sino en el esquema de generacion: el modelo produce tres bloques delimitados por etiquetas —exploracion, examen y respuesta— que reproducen una dinamica dialectica sobre pesos compartidos. El autor lo describe como un "array de colision multi-modelo colapsado en una sola arquitectura": la diversidad arquitectonica que normalmente produce insights novedosos se recrea mediante modos cognitivos condicionados por rol.

El pipeline de entrenamiento tiene cuatro etapas. Primero, destilacion multi-profesor desde Qwen3-30B-A3B (Instruct, Thinking y Coder) hacia Qwen3-1.7B con destilacion ponderada por prueba y amplificacion de perdida de 2,25x en tokens de razonamiento. Segundo, refinamiento DISC (Discrepancy Calculus) para detectar y preservar fronteras estructurales en la distribucion del profesor. Tercero, destilacion topologica de flujo continuo con ventaneo guiado por topologia desde Qwen3-30B-A3B-Thinking, con descomposicion de variacion acotada (suave, saltos y deriva), amplificacion de posiciones de salto a 3 sigma y curriculum de cuatro fases de facil a dificil. Cuarto, SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea directamente a la fase de exploracion y la columna `solution` se divide en examen y respuesta. La configuracion de SFT usa longitud maxima de 2048, batch efectivo de 16, learning rate 5e-6 con coseno, 32 pasos de warmup, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100.

El autor menciona el fenomeno de "ghost imprinting": la destilacion secuencial desde multiples profesores deja campos residuales en el espacio de pesos que producen capacidades ausentes en cualquiera de los profesores por separado, como contenido literario emergente a partir de datos de entrenamiento exclusivamente fisicos.

## Capacidades

- Generacion de texto conversacional y de formato largo en ingles.
- Razonamiento estructurado en tres fases con autocritica explicita: exploracion, examen adversarial y sintesis.
- Razonamiento matematico y derivacion formal, incluyendo demostraciones (el ejemplo de la model card es la demostracion del teorema del valor medio).
- Generacion de codigo, heredada de la destilacion desde la variante Coder de Qwen3-30B-A3B.
- Deteccion y correccion de errores propios mediante la fase de examen.
- Capacidad de razonamiento extendido y derivacion creativa, segun el autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el bucle de tres fases es el unico mecanismo multi-paso documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de razonamiento con etiquetas explore/examine/response; no se documenta vision ni audio.

## Casos de uso

- Demostracion matematica asistida: el modelo puede generar pruebas paso a paso y usar la fase de examen para detectar errores en su propia derivacion antes de emitir la respuesta final, lo que resulta adecuado para entornos educativos y de verificacion formal.
- Generacion de codigo con revision interna: gracias a la destilacion desde Qwen3-30B-A3B-Coder y al bucle de autocritica, puede integrarse en pipelines donde el codigo generado se revisa en la fase de examen antes de entregarse, reduciendo errores sintacticos y logicos basicos.
- Prototipado en el borde: con 1.700 millones de parametros y cuantizaciones GGUF Q4_K_M, cabe en dispositivos con recursos limitados y permite razonamiento estructurado sin conexion a la nube.
- Educacion y tutoria automatizada: el desglose explicito entre exploracion, examen y respuesta hace visible el proceso de razonamiento, lo que facilita la revision pedagogica de los pasos intermedios.
- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio reproducible de destilacion multi-profesor, destilacion topologica y SFT sobre trazas de razonamiento, con papers y datasets publicados.
- Analisis y sintesis de documentos cortos: con 2048 tokens de contexto, es adecuado para resumir o reescribir fragmentos breves en ingles con una fase de autocorreccion previa.
- Generacion de contenido creativo con derivacion: la fase de exploracion permite especulacion y derivacion libre antes de la sintesis, util para escritura asistida y generacion de hipotesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4-4 GB en BF16/F16; unos 1,8-2,2 GB en Q4_K_M; unos 2,5-3 GB en Q5_K_M; unos 3,2 GB en Q8_0.
- GPU recomendadas: NVIDIA H100 para entrenamiento (segun la model card); para inferencia, cualquier GPU con al menos 4 GB de VRAM en BF16, como RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en cuantizacion Q4_K_M, y en 6-8 GB en precision completa.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (variantes GGUF), y previsiblemente vLLM y TGI por ser un transformer estandar de Qwen3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2,03 B | 2048 | Apache 2.0 | Hugging Face, GGUF, Ollama | Bucle de tres fases y destilacion multi-profesor |
| Qwen3-1.7B | 1,7 B | no disponible en esta ficha | Apache 2.0 | Hugging Face, GGUF, Ollama | Modelo base; sin bucle de autocritica |
| DualMind | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante entrenada con LogicInference_OA, orientada a logica formal |
| Qwen3-30B-A3B | 30 B (MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face | Profesor del pipeline; mucho mayor y no desplegable en el borde |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a un modelo de 1.700 millones de parametros, especialmente en dominios especializados.
- La autocritica no garantiza correccion: la fase de examen puede validar razonamientos erroneos.
- El modelo esta entrenado sobre trazas de razonamiento de un modelo propietario (Opus 4.6); conviene revisar las condiciones de uso de esos datos en produccion.
- La terminologia del autor (Discrepancy Calculus, ghost imprinting) no cuenta con validacion independiente en la informacion disponible; los resultados deben tratarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan evaluaciones de seguridad, sesgos ni robustez.
- El modelo base es un finetune de investigacion con pocas descargas (1.878) y likes (5); no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Version GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo base DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia DualMind: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper de metodologia (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Ollama: `ollama run reaperdoesntrun/DualMinded-1.7B`
