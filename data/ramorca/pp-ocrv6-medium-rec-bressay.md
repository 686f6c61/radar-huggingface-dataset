# ramorca/pp-ocrv6-medium-rec-bressay

## Resumen

Este repositorio contiene un modelo de reconocimiento de texto manuscrito en portugues obtenido mediante fine-tuning de `PP-OCRv6_medium_rec`, el reconocedor de la familia PaddleOCR de PaddlePaddle. El autor, ramorca, lo ha entrenado sobre el conjunto BRESSAY, un corpus de lineas manuscritas en portugues, y lo distribuye como modelo de inferencia Paddle exportado para ser consumido por la herramienta de evaluacion `htrbench` a traves del parametro `--model-dir`. No se trata de un modelo generativo ni de un LLM, sino de un reconocedor CTC especializado en lineas de texto manuscrito.

El interes del modelo es acotado pero concreto: demuestra la adaptacion de un reconocedor OCR industrial a un dominio especifico (escritura manuscrita en portugues) con un coste de entrenamiento minimo (0,090 GPU-horas, early stopping en la epoca 16) y una mejora sustancial frente al modelo base en zero-shot sobre el mismo conjunto de test. La ficha tecnica debe leerse, por tanto, como la de un checkpoint de investigacion mas que como la de un modelo listo para produccion.

La informacion disponible es limitada: el repositorio ocupa 0,1 GB, no tiene descargas ni likes, no declara licencia y la model card solo documenta el proceso de entrenamiento y una tabla de evaluacion sobre 1.000 lineas de test. No hay datos publicados sobre arquitectura interna mas alla de la entrada 3x48x320 y el decodificado CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR basado en PaddleOCR (PP-OCRv6_medium_rec), cabecera CTC; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 3x48x320; `max_text_length=175`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) |
| Licencia | no disponible (la model card remite a las licencias del modelo base y del dataset) |
| Formato de pesos | Paddle inference (`inference.json`, `inference.pdiparams`, `inference.yml`); tarball `export.tar.gz` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de PaddleOCR, la libreria de vision de PaddlePaddle. La model card no detalla la arquitectura interna (backbone, capas, dimension del vocabulario), pero si confirma que se trata de un reconocedor con decodificacion CTC, entrada de imagen de 3x48x320 pixeles y longitud maxima de texto de 175 caracteres. El checkpoint se exporta como modelo de inferencia Paddle, que es el formato que consume `htrbench`.

El entrenamiento se realizo sobre todas las lineas del split `training` de BRESSAY: 19.565 recortes, 19.561 tras la limpieza de etiquetas, con semilla 42. Los splits de validacion y test no se usaron en entrenamiento. La configuracion (`configs/treino/paddle_rec.yaml`) emplea optimizador Adam, scheduler coseno, learning rate 1e-4, warmup de 1 paso, batch de 64, regularizacion L2 de 3e-5 y 30 epocas planificadas. El entrenamiento se detuvo por early stopping en la epoca 16, con el mejor checkpoint en la epoca 11 (CER de validacion 0,7956 y accuracy de validacion 0,781 %). El coste total fue de 0,090 GPU-horas. Se documentan los hashes SHA-256 de la configuracion, del manifiesto de datos y del directorio de pesos, lo que facilita la reproducibilidad.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en portugues sobre imagenes de entrada de 3x48x320 pixeles.
- Salida de transcripcion de hasta 175 caracteres por linea (`max_text_length=175`).
- Integracion con el benchmark `htrbench` mediante `--model-dir` y motor `paddle`.
- Evaluacion reproducible con el contrato de runs adaptados (`checkpoint` + `weights` + `adaptation`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es exclusivamente un reconocedor OCR.
- Capacidad multilingue limitada al portugues; no hay evidencia de transferencia a otros idiomas.

## Casos de uso

- Digitalizacion de archivos manuscritos en portugues: el modelo transcribe lineas de documentos historicos o administrativos escaneados, siempre que se segmenten previamente en lineas de 48x320 pixeles.
- Investigacion en HTR (handwritten text recognition): sirve como baseline adaptado en el benchmark BRESSAY para comparar tecnicas de fine-tuning sobre reconocedores OCR industriales.
- Construccion de pipelines de transcripcion asistida: combinado con un detector de lineas, permite generar transcripciones preliminares que un revisor humano corrige despues, dado el CER elevado del modelo.
- Evaluacion de modelos base de PaddleOCR: el contraste entre el modelo fine-tuned (CER 0,801) y el zero-shot (CER 0,984) cuantifica la ganancia de adaptar un OCR generico a un dominio manuscrito concreto.
- Prototipado rapido de reconocedores especializados: el bajo coste de entrenamiento (0,090 GPU-horas) hace viable replicar el proceso para otros corpus o idiomas con recursos minimos.
- Docencia y experimentacion con PaddleOCR: el repositorio incluye configuracion, manifiestos y hashes que permiten reproducir el entrenamiento paso a paso en entornos academicos.

## Benchmarks y rendimiento

Evaluacion sobre 1.000 lineas de test del split de BRESSAY, motor `paddle`, misma preparacion de imagen (resize 48x320) y mismo decodificado CTC:

| Run | CER | EM | EM@80 | WER |
|---|---|---|---|---|
| Fine-tuned (este modelo) | 0,801 (IC 95 %: 0,788-0,813) | 0,004 | 0,028 | 0,978 |
| Zero-shot PP-OCRv6_medium_rec | 0,984 (IC 95 %: 0,976-0,990) | 0,000 | 0,009 | 0,996 |

El fine-tuning reduce el CER en 0,183 puntos absolutos y multiplica por siete la tasa de coincidencia exacta a umbral 80 (EM@80), aunque los valores absolutos siguen siendo muy altos: un CER de 0,801 implica que mas del 80 % de los caracteres se transcriben incorrectamente. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) y la entrada 3x48x320, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA compatible con PaddlePaddle; el entrenamiento se ejecuto en GPU (0,090 GPU-horas), pero no se especifica el modelo concreto.
- Cabe en GPU consumer: si, previsiblemente en cualquier tarjeta con al menos 2-4 GB de VRAM, aunque no hay medicion publicada.
- Opciones de despliegue: motor Paddle (`--engine paddle`) a traves de `htrbench`; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER en BRESSAY test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (fine-tuned) | no disponible | 3x48x320, max 175 caracteres | 0,801 | no disponible | Hugging Face (ramorca) |
| PP-OCRv6_medium_rec (base) | no disponible | 3x48x320, max 175 caracteres | 0,984 (zero-shot) | no disponible | Hugging Face (PaddlePaddle) |
| Otros reconocedores HTR para portugues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base. No se dispone de datos de otros reconocedores HTR en portugues evaluados sobre el mismo split de BRESSAY.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: CER de 0,801 y WER de 0,978 sobre el test de BRESSAY; el modelo no es apto para transcripcion automatica sin revision humana.
- La accuracy de validacion reportada (0,781 %) es extremadamente baja y sugiere que el entrenamiento no converge a un reconocedor utilizable en produccion.
- Entrenado solo con 19.561 lineas y durante 11 epocas efectivas; el early stopping en la epoca 16 indica sobreajuste o estancamiento temprano.
- Dominio restringido: solo portugues manuscrito del corpus BRESSAY; no hay evidencia de generalizacion a otros estilos de escritura, impresos o idiomas.
- Licencia no declarada: la model card remite a las licencias del modelo base y del dataset, por lo que el uso comercial requiere verificarlas por separado antes de redistribuir pesos derivados.
- Sin datos de sesgos, alucinacion (no aplica en sentido generativo) ni robustez ante imagenes degradadas.
- Formato de pesos exclusivo de Paddle; no hay conversion a otros formatos ni soporte documentado fuera de `htrbench`.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramorca/pp-ocrv6-medium-rec-bressay
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Dataset y benchmark BRESSAY (referencia de la model card): `rafaelmcavalcante/bressay-htr-bench`, issue #13
- Libreria PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- No se han encontrado en la informacion disponible papers, blogs, repositorios de entrenamiento ni demos adicionales.
