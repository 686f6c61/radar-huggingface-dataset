# Phon-t/looped-nsa-dit

## Resumen

Looped NSA DiT es un modelo de generacion de imagenes incondicional de tipo Diffusion Transformer (DiT) con atencion dispersa nativa (Native Sparse Attention, NSA) de inspiracion DeepSeek. Lo desarrolla el usuario Phon-t y se distribuye bajo licencia MIT. El modelo se entrena desde cero sobre 21.551 caras de anime a resolucion 64x64, con un objetivo de flow matching rectificado (rectified flow).

La propuesta tecnica es un transformer "looped": en lugar de apilar muchas capas unicas, reutiliza 2 bloques unicos durante 4 iteraciones (8 bloques efectivos) con un total de aproximadamente 6 millones de parametros. Incorpora NSA con tamano de bloque 4 y top-k 8, AdaLN-Zero y QK-Norm, y mantiene pesos EMA. Es un modelo de investigacion pequeno, pensado para explorar atencion dispersa en difusion y para inferencia en navegador via ONNX, no como generador de produccion.

Su relevancia es experimental: demuestra que un DiT de ~6M de parametros puede entrenarse en 5.000 pasos con perdida final ~0.18 y generar caras de anime reconocibles a 64x64, con un coste computacional minimo y exportacion directa a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con bloques en bucle (looped) y Native Sparse Attention (NSA) |
| Parametros totales | ~6M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de imagen 64x64, patch 2) |
| Tipos de cuantizacion | fp32 (checkpoint .pt), fp16 (.pt), ONNX (precision no especificada) |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx), config.json |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer con patch size 2, dimension 384 y 6 cabezas de atencion. La innovacion principal es el bucle de bloques: solo existen 2 bloques unicos que se aplican 4 veces, lo que reduce el numero de parametros unicos manteniendo profundidad efectiva de 8 bloques. La atencion es Native Sparse Attention (NSA) con tamano de bloque 4 y seleccion top-k de 8 bloques, un mecanismo de atencion dispersa inspirado en DeepSeek que reduce el coste cuadratico de la atencion. Se anaden AdaLN-Zero para la modulacion de la escala y el desplazamiento, y QK-Norm para estabilizar el entrenamiento.

El entrenamiento usa rectified flow (flow matching) con 5.000 pasos, batch 32, optimizador AdamW y learning rate 3e-4, alcanzando una perdida final de aproximadamente 0.18. El dataset son 21.551 caras de anime a 64x64. Se mantienen pesos EMA para la inferencia. El muestreo se realiza con integracion de Euler; el autor indica que 12-24 pasos es el punto optimo y que 80 pasos produce resultados casi identicos.

## Capacidades

- Generacion de imagenes incondicional (sin prompt de texto) de caras de anime a 64x64.
- Muestreo por flow matching con integracion de Euler configurable (12-24 pasos recomendados).
- Exportacion a ONNX para inferencia en navegador y con ONNX Runtime.
- Pesos en fp32 y fp16 para reducir huella de memoria.
- No soporta texto, tool calling, agentes, vision de entrada ni capacidades multilingues: es un generador de imagenes puro.

## Casos de uso

- Investigacion sobre atencion dispersa en difusion: el modelo permite estudiar el efecto de NSA con block size 4 y top-k 8 en un DiT pequeno, comparando calidad frente a atencion densa con coste de entrenamiento minimo.
- Experimentos de arquitecturas looped: sirve para validar el reuso de bloques (2 bloques x 4 loops) como alternativa a apilar capas unicas, midiendo perdida y calidad de muestra.
- Demos educativas en navegador: el export ONNX y la demo web permiten mostrar generacion de imagenes en cliente sin GPU, util en talleres y cursos.
- Prototipado rapido de pipelines de flow matching: con 5.000 pasos y ~6M de parametros, es viable reentrenar en una GPU consumer para probar variantes de rectified flow.
- Generacion de avatares o sprites de baja resolucion en prototipos de juegos: a 64x64 y con estetica de anime, puede alimentar placeholders o assets temporales.
- Benchmark de inferencia ONNX Runtime: util para medir latencia y throughput de un DiT pequeno en distintos backends y precisiones (fp32 vs fp16).
- Estudio de sesgos y artefactos en generacion facial: el propio autor documenta ojos y bocas desalineados, lo que lo hace util como caso de analisis de fallos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~6M de parametros, el checkpoint fp32 ocupa decenas de MB y la inferencia cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: ninguna en concreto; cualquier GPU con soporte PyTorch o ONNX Runtime es suficiente (RTX 4090, A100, H100 quedan sobredimensionadas).
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna; el repo completo pesa 0.1 GB.
- Opciones de despliegue: PyTorch directo, ONNX Runtime (incluido en navegador), y la demo web del autor.
- Latencia y throughput estimados: no disponibles; el autor solo indica que 12-24 pasos de Euler es el rango optimo de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped NSA DiT (este) | ~6M | 64x64, sin texto | DiT looped + NSA, flow matching | MIT | Hugging Face, ONNX, demo web |
| DiT (Peebles et al.) | ~33M-458M segun variante | 32x32-256x256, condicional a clase | DiT clasico denso | MIT (repos de referencia) | GitHub |
| Modelos de difusion de anime a 64x64 | no disponible | 64x64 | U-Net o DiT | variable | no disponible |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada; la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Salida a 64x64 con aspecto suave y pictorico; ojos y bocas aparecen a veces desalineados, segun el propio autor.
- Modelo de investigacion pequeno: no apto como generador de produccion.
- Generacion incondicional: no acepta prompts de texto ni control fino sobre el contenido.
- Entrenado solo con caras de anime; no generaliza a otros dominios ni estilos.
- Sesgos de dataset no analizados en la model card; al ser un dataset de anime, hereda los sesgos esteticos y de representacion del mismo.
- Riesgo de artefactos y fallos anatomicos en la cara por la baja resolucion y el tamano reducido.
- Licencia MIT: permite uso comercial, pero el autor advierte explicitamente que no es un generador de produccion.
- No hay informacion sobre idiomas ni sobre evaluaciones cuantitativas de calidad (FID, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Phon-t/looped-nsa-dit
- Repositorio GitHub: https://github.com/phon-t/looped-nsa-dit
- Demo en navegador: https://phon-t.github.io/looped-nsa-dit/
