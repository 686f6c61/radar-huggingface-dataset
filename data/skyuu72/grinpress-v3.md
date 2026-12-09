# skyuu72/grinpress-v3

## Resumen

grinpress v3 es un modelo de generación de imagen a texto (text-to-image) de dominio muy restringido: dibuja caras sonrientes estilizadas (smiley, sad, meh, wink, angry, dead, uwu) sobre papel sepia, con una cadena de texto de hasta 14 caracteres colocada al lado. Lo desarrolla el usuario skyuu72 y se distribuye bajo licencia MIT. No es un modelo de propósito general: es un modelo pequeño y especializado, destilado de un profesor de rectified flow, que resuelve un problema concreto de síntesis controlada de tipografía y caras a 128 px.

La arquitectura es un pipeline de difusión por rectified flow (un codificador de texto y una U-Net) que ha sido destilado en un estudiante de 2 o 4 pasos y exportado a ONNX en fp32 e INT8 dinámico. El interés técnico reside en su eficiencia: corre en CPU sin GPU, con un objetivo de unos 0,65 s por imagen a 128 px, y en su evaluación rigurosa mediante un juez OCR CRNN propio con métricas publicadas.

El modelo es relevante como ejemplo de destilación agresiva de un diffusion model a pocos pasos, cuantización INT8 para CPU y validación con OCR exacto. Su alcance es deliberadamente estrecho: no genera escenas abiertas ni sigue prompts complejos, y su utilidad práctica se limita a pruebas de concepto, generación de assets de estilo periódico y experimentos de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow (text encoder + U-Net), destilado a estudiante de 2/4 pasos |
| Parametros totales | no disponible (U-Net INT8 89,5 MB; text encoder INT8 2,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada de texto (input_ids [B,128]) |
| Tipos de cuantizacion | fp32, fp16 (safetensors), INT8 dinamico (solo MatMul/Gemm) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), safetensors (fp16) |
| Resolucion de imagen | 128 x 128 px |
| Pasos de muestreo | 2 o 4 (estudiante); 50 Euler + CFG 5 (profesor) |
| Modelo base | skyuu72/grinpress |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilación de un profesor de rectified flow entrenado con 50 pasos Euler y CFG 5, comprimido en un estudiante que genera en 2 o 4 pasos. El pipeline consta de un codificador de texto (entrada `input_ids int64[B,128]` y `attention_mask`, salida `context f32[B,128,256]`) y una U-Net que recibe la imagen latente ruidosa `x_t f32[B,3,128,128]`, el paso temporal `t f32[B]` y el contexto, y devuelve el campo de velocidad `v`. El muestreo se realiza con Euler sobre `t = 1 - i/steps`.

El estudiante exportado corresponde a la EMA final del paso 20000, no al mejor checkpoint de validación. La cuantización INT8 dinámica se aplica solo a operaciones MatMul/Gemm y produce un error pequeño pero medible: diferencia máxima de velocidad 0,184, media 0,0022 y diferencia media de imagen de 0,098 en valores de píxel. El repositorio incluye además un juez OCR CRNN afinado en la etapa 0b, usado para evaluar la fidelidad del texto generado. No se detalla en la información disponible el volumen de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de caras sonrientes estilizadas: siete expresiones (smiley, sad, meh, wink, angry, dead, uwu).
- Renderizado de texto de hasta 14 caracteres junto a la cara, sobre papel sepia con estética de periódico.
- Control de posición de la cara (por ejemplo, "face on the right").
- Generación en 2 o 4 pasos de muestreo, con inferencia en CPU.
- Ejecución en ONNX Runtime sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de assets de estilo periódico: el modelo produce caras con texto corto sobre papel sepia, adecuado para maquetas de periódicos, cómics o viñetas satíricas donde se necesite un elemento gráfico repetible y de bajo coste.
- Pruebas de concepto de destilación: sirve como referencia reproducible para evaluar cómo un diffusion model de rectified flow se comprime a 2 o 4 pasos y se cuantiza a INT8 sin pérdida grave de fidelidad.
- Benchmark de OCR sintético: al generar texto controlado con un juez CRNN incluido, puede usarse para crear datasets sintéticos de OCR de tipografía estilizada y validar pipelines de reconocimiento.
- Inferencia en dispositivos sin GPU: con 0,27 s por imagen en 2 pasos sobre CPU con AVX-512 VNNI, es viable en servidores modestos, portátiles o entornos edge para generar iconos o avatares de texto corto.
- Generación de avatares y stickers: las siete expresiones y el texto corto permiten crear avatares personalizados con iniciales o mensajes breves para aplicaciones de mensajería.
- Docencia y demostraciones: su tamaño reducido (0,3 GB de repo) y su licencia MIT lo hacen apto para talleres sobre difusión, destilación y cuantización en CPU.
- Validación de pipelines ONNX: sirve para probar integraciones de onnxruntime, cuantización dinámica y exportación de modelos de difusión en entornos de CI.

## Benchmarks y rendimiento

Métrica principal: CRNN exact match sensible a mayúsculas sobre las 48 cadenas reservadas de grid48. Los estudiantes se evalúan como el ONNX INT8 distribuido.

| Modelo | grid48 CRNN exact | CRNN char acc | Tesseract exact |
|---|---|---|---|
| Profesor (mejor checkpoint, paso 13000) | 1,0 (48/48) | no disponible | no disponible |
| Estudiante 4 pasos (INT8 ONNX) | 0,958 (46/48) | 0,991 | 0,729 |
| Estudiante 2 pasos (INT8 ONNX) | 0,9375 (45/48) | 0,983 | 0,708 |
| Renders de referencia procedurales | 0,979 (47/48) | 0,998 | 0,542 |

En grid14 (profesor frente a estudiante), CRNN exact: referencia 1,0, profesor 0,929, estudiante 4 pasos 1,0, estudiante 2 pasos 1,0.

Velocidad en CPU (imagen completa a batch 1, 128 px, onnxruntime CPU EP, tras calentamiento; Intel Xeon 8 vCPU con AVX-512 VNNI y AMX-INT8, 15 GB RAM, 8 hilos):

| Combinación INT8 | Media ± desviación (30 reps) | Mediana (10 reps) |
|---|---|---|
| 2 pasos | 0,270 s ± 0,021 | 0,305 s |
| 4 pasos | 0,540 s ± 0,040 | 0,534 s |

En el runtime CPU de Colab (Intel Xeon a 2,20 GHz, 12 hilos) la misma combinación INT8 dio 0,536 s (2 pasos) y 0,988 s (4 pasos) de mediana, por lo que 4 pasos no alcanzó el objetivo de 0,65 s en ese hardware.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU. El U-Net INT8 ocupa 89,5 MB y el text encoder INT8 2,0 MB.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se han publicado mediciones en GPU.
- Cabe en cualquier CPU consumer moderna; el rendimiento depende críticamente de las instrucciones INT8 disponibles (AVX-512 VNNI y AMX-INT8 mejoran mucho la velocidad).
- Opciones de despliegue: ONNX Runtime (CPU EP) es la vía documentada; también se puede usar PyTorch con el checkpoint fp16 en safetensors.
- Latencia: 0,27 s (2 pasos) y 0,54 s (4 pasos) de media en el hardware de referencia; hasta 0,54 s y 0,99 s de mediana en CPU de Colab.
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El modelo es de dominio muy restringido y no existen alternativas directamente equivalentes documentadas en la ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grinpress v3 | no disponible | 128 tokens | grid48 CRNN 0,958 (4 pasos) | MIT | Hugging Face, ONNX |
| Alternativas de text-to-image general | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo genera caras sonrientes con texto de hasta 14 caracteres sobre papel sepia; no sigue prompts abiertos ni genera escenas.
- El texto largo (12-14 caracteres) produce glifos de 5-6 px y es el punto débil: 4 pasos baja a 0,918 de exactitud en la prueba de estrés.
- Fallos observados a nivel de carácter: letras duplicadas ("HHi!"), "m" malformada ("snol bean"), manchas de tinta entre palabras y espacios comprimidos.
- El juez OCR CRNN tiene una precisión de aproximadamente el 98 % (47/48 en la puerta de validación, que fue superada por aprobación del usuario con CRNN_GATE=0,979); todas las métricas CRNN dependen de un juez con ese margen de error.
- El estudiante exportado es la EMA del paso 20000, no el mejor checkpoint de validación; el historial de validación en PyTorch alcanzó 0,979 en 4 pasos en pasos anteriores.
- La cuantización INT8 introduce un error real aunque pequeño (diferencia máxima de velocidad 0,184).
- Solo soporta inglés.
- La velocidad depende mucho del hardware: en CPU sin VNNI/AMX el objetivo de 0,65 s puede no cumplirse.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento no se detallan, por lo que conviene revisar posibles restricciones heredadas.
- Riesgo de alucinación tipográfica: el modelo puede deformar el texto solicitado, especialmente en mayúsculas mixtas y puntuación, aunque la prueba de estrés reporta cero fallos en esos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/grinpress-v3
- Modelo base: https://huggingface.co/skyuu72/grinpress
