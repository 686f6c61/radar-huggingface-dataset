# rigel08/twelve-to-one-ecg

## Resumen

Twelve to One es un conjunto de tres modelos de clasificación de electrocardiogramas (ECG) desarrollados por el autor independiente rigel08. El objetivo del proyecto es demostrar que un modelo entrenado con 12 derivaciones puede adaptarse para funcionar con solo 2 derivaciones (I y II) o incluso con una única derivación (Lead I), que es la que registran la mayoría de relojes inteligentes. Cada modelo puntúa cinco clases diagnósticas: normal, infarto de miocardio, alteración del segmento ST/T, trastorno de conducción e hipertrofia.

Técnicamente son tres redes ResNet 1D de la variante `resnet1d_wang`, exportadas a ONNX y también disponibles como checkpoints de PyTorch. Procesan ventanas de 2,5 segundos a 100 Hz y en inferencia promedian las salidas de 7 ventanas solapadas para cubrir los 10 segundos de registro. El modelo de 12 derivaciones alcanza un AUROC macro de 0,929 en el fold de test de PTB-XL, mientras que el de una sola derivación baja a 0,839.

El interés del proyecto reside en su enfoque práctico hacia la monitorización cardiovascular con wearables: cuantifica explícitamente la pérdida de rendimiento al reducir derivaciones (por ejemplo, el infarto inferior cae de 0,940 a 0,756 con solo Lead I). Es un modelo de investigación, no un dispositivo médico, entrenado exclusivamente con datos retrospectivos públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet 1D (variante `resnet1d_wang`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 s de ECG a 100 Hz (1000 muestras por derivación), procesadas en 7 ventanas de 250 muestras |
| Tipos de cuantización | no disponible (se distribuyen pesos en precisión completa, ONNX y PyTorch) |
| Idiomas soportados | no aplica (modelo de señal, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`ecg_12.onnx`, `ecg_2.onnx`, `ecg_1-leadI.onnx`) y PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los tres modelos comparten la arquitectura `resnet1d_wang`, una red residual unidimensional diseñada para señales fisiológicas. La entrada es una matriz de forma (lote, derivaciones, 250), es decir, ventanas de 2,5 segundos a 100 Hz. La salida son logits para las cinco clases diagnósticas junto con un vector de características intermedias. En inferencia se generan 7 ventanas solapadas que cubren los 10 segundos de registro, se promedian sus logits y se aplica un escalado de temperatura por modelo para obtener probabilidades calibradas, junto con umbrales de decisión por clase.

El entrenamiento utiliza PTB-XL v1.0.3 (Wagner et al., 2020), con los folds oficiales a nivel de paciente: 1–8 para entrenamiento, 9 para validación y 10 para test. Durante el entrenamiento se aplican recortes aleatorios de 2,5 segundos. La calibración de temperatura y los umbrales por clase se ajustaron sobre el fold de validación 9. No se menciona el uso de RLHF, DPO ni técnicas de aumento de datos más allá del recorte aleatorio. Cada conjunto de derivaciones tiene su propio modelo entrenado de forma independiente, con una sola semilla por modelo.

## Capacidades

- Clasificación de ECG de 10 segundos en cinco superclases diagnósticas: normal, infarto de miocardio, alteración ST/T, trastorno de conducción e hipertrofia.
- Funcionamiento con tres configuraciones de derivaciones: 12 derivaciones completas, 2 derivaciones (I y II) y una sola derivación (Lead I).
- Salida de probabilidades calibradas mediante escalado de temperatura, con umbrales de decisión por clase.
- Exposición de características intermedias (`features`) además de los logits, lo que permite reutilizar el extractor en tareas posteriores.
- Entrada estandarizada: 10 s a 100 Hz en milivoltios, derivaciones en orden I, II, III, aVR, aVL, aVF, V1–V6.
- Inferencia ligera mediante ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Monitorización con reloj inteligente: el modelo de Lead I permite puntuar las cinco clases diagnósticas a partir de la señal de una única derivación, que es la que capturan la mayoría de wearables con ECG. Es adecuado para prototipos de detección temprana de alteraciones.
- Triaje previo en dispositivos de consumo: con el modelo de 2 derivaciones (I y II) se obtiene un AUROC de 0,897, útil para aplicaciones que requieren más precisión que Lead I sin llegar a un ECG clínico completo.
- Investigación en cardiología computacional: los checkpoints de PyTorch y la función `build()` del repositorio permiten reentrenar o hacer fine-tuning sobre cohortes propias.
- Detección de infarto de miocardio en cribados retrospectivos: el modelo de 12 derivaciones alcanza 0,929 de AUROC macro y sirve como línea base para estudios sobre datos de PTB-XL.
- Integración en pipelines de análisis de señal: al exportarse a ONNX y ejecutarse con ONNX Runtime sobre numpy, se puede incrustar en servicios backend o aplicaciones móviles sin dependencias pesadas.
- Evaluación de la degradación por reducción de derivaciones: el proyecto cuantifica explícitamente la caída de rendimiento (por ejemplo, infarto inferior de 0,940 a 0,756), lo que resulta útil para decidir qué derivaciones merece la pena capturar en un dispositivo.
- Docencia y demostración: el Space de Hugging Face permite probar el modelo en el navegador sin instalación, adecuado para talleres sobre IA aplicada a salud.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre PTB-XL, fold de test 10 (2.158 ECG), AUROC macro:

| Derivaciones | Modelo individual (1 semilla) | Cifra del proyecto |
|---|---|---|
| 12 derivaciones | 0,929 | 0,930 (ensemble de 3 semillas, IC 95% 0,923–0,936) |
| 2 derivaciones (I, II) | 0,897 | 0,898 |
| Lead I (reloj) | 0,839 | 0,839 |

Datos adicionales de la model card: el ensemble de 12 derivaciones obtiene 0,852 en un hospital no visto (Georgia, EE. UU.). Con solo Lead I, el AUROC de infarto inferior cae de 0,940 a 0,756.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una ResNet 1D de pequeño tamaño y distribuirse en ONNX, la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna (RTX 4090, A100, H100) ejecutaría la inferencia con holgura, pero no es necesaria.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se publican cifras de memoria.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor), PyTorch con los checkpoints `.pt` y la función `build()` del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twelve to One (este) | ResNet 1D | 12, 2 o 1 derivación | AUROC macro 0,929 (12 deriv.), 0,839 (Lead I) | CC BY 4.0 | Hugging Face, ONNX y PyTorch |
| Benchmark publicado en PTB-XL (referencia citada en la model card) | no disponible | 12 derivaciones | ~0,930 según el autor | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Entrenado y evaluado solo con datos retrospectivos públicos de una única fuente (Alemania, dispositivos de 1989–1996), con una única validación externa en EE. UU.
- La etiqueta "smartwatch" se refiere a Lead I extraída de un registro de 12 derivaciones, no a la señal real, más ruidosa, de un reloj.
- Cada conjunto de derivaciones tiene un único modelo por semilla; la cifra de 0,930 corresponde a un ensemble de 3 semillas, no al modelo individual.
- Pérdida notable de rendimiento con una sola derivación en infarto inferior (0,940 a 0,756), lo que limita su uso en esa indicación.
- No se documentan sesgos demográficos ni análisis de subgrupos.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la ausencia de validación clínica desaconseja cualquier aplicación en producción sanitaria.
- No se publican cifras de cuantización, latencia ni requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/rigel08/twelve-to-one-ecg
- Demo en el navegador (Space): https://huggingface.co/spaces/rigel08/twelve-to-one-ecg
- Código, entrenamiento y resultados completos: https://github.com/rigel08/ecg-wearable-diagnosis
- Perfil de GitHub: https://github.com/rigel08
- Portafolio: https://rigel08.github.io/portfolio-site/
- Todos los modelos y demos del autor: https://huggingface.co/rigel08
