# was177/trustflow-detector

## Resumen

TrustFlow detector es un autoencoder denso de reconstruccion publicado por el autor was177 (equipo Hydra, Sathyabama Institute of Science and Technology) como linea base de deteccion de anomalias en redes de distribucion de agua. El modelo se entrena exclusivamente con datos libres de ataques del benchmark BATADAL (43 canales de sensores y actuadores) y marca una lectura como anomala cuando el error de reconstruccion (MSE entre caracteristicas) supera el percentil 99,5 de los errores de validacion sin ataque.

Su relevancia no reside en el rendimiento aislado, sino en su papel dentro del articulo TrustFlow, galardonado con el Best Theme Award (Theme 3: Smart, Digital and AI-Enabled Water Systems) en el Khalifa University-UNESCO Global Water Hackathon 2026, presentado en la UN Water Conference de Abu Dabi. El modelo sirve como objetivo de un ataque de ocultacion de caja blanca que reduce su recall de 0,65 a 0,00, lo que motiva la propuesta de TrustFlow: anadir invariantes fisicas y energeticas (balance de caudal y sal, relaciones de membrana, energia de bombas) que el atacante no puede falsear simultaneamente.

Arquitectonicamente es un autoencoder muy pequeno (43 -> 32 -> 16 -> 8 -> 16 -> 32 -> 43, con ReLU entre capas), con 4.179 parametros en total, entrenado con Adam, perdida MSE y parada temprana. No es un modelo de lenguaje ni un transformer: es un detector tabular de ciberseguridad para sistemas ciberfisicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder denso (MLP) simetrico: 43 -> 32 -> 16 -> 8 -> 16 -> 32 -> 43, activacion ReLU entre capas |
| Parametros totales | 4.179 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial; entrada de 43 caracteristicas por muestra) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no aplica: modelo numerico tabular) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un autoencoder completamente conectado y simetrico con capas de 43, 32, 16, 8, 16, 32 y 43 neuronas, con ReLU entre capas y un cuello de botella de 8 dimensiones. La entrada son 43 canales de sensores y actuadores del benchmark BATADAL, normalizados con media y escala almacenadas en `config.json` (`scaler_mean`, `scaler_scale`). El entrenamiento emplea el optimizador Adam con perdida MSE y parada temprana, usando unicamente datos sin ataque del conjunto BATADAL.

La regla de alarma es determinista: se marca una lectura cuando el MSE de reconstruccion entre caracteristicas supera el percentil 99,5 de los errores de validacion libres de ataque, valor almacenado en el campo `threshold` de `config.json`. No se documenta el numero de tokens, epocas, tamano del conjunto de entrenamiento ni si hubo tecnicas de regularizacion adicionales; esos datos figuran como no disponibles. La innovacion tecnica destacable no esta en la arquitectura del autoencoder, sino en su uso como banco de pruebas de ataques de ocultacion y en la propuesta complementaria de invariantes fisicas del articulo TrustFlow.

## Capacidades

- Deteccion de anomalias no supervisada en series tabulares de 43 caracteristicas mediante error de reconstruccion.
- Calculo de una puntuacion continua de anomalia (MSE por muestra) y una alarma binaria segun umbral calibrado.
- Normalizacion integrada de las entradas con parametros persistidos en `config.json`.
- Inferencia en CPU o GPU con PyTorch y carga de pesos con `safetensors.torch.load_file`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Deteccion de intrusiones en redes de distribucion de agua: el modelo reconstruye las 43 lecturas de sensores y actuadores y marca como anomalos los instantes cuyo MSE supera el umbral, lo que permite identificar manipulaciones de caudal, presion o nivel en un entorno SCADA simulado.
- Banco de pruebas para investigacion en ataques adversariales: al ser un detector de caja blanca con pesos publicos, se usa para reproducir el ataque de ocultacion que lleva el recall de 0,65 a 0,00 y medir la eficacia de contramedidas como TrustFlow.
- Validacion de invariantes fisicas: sirve como linea base frente a la que comparar detectores que incorporan balance de caudal y sal, relaciones de membrana y energia de bombas en plantas de osmosis inversa de agua de mar.
- Prototipado academico de deteccion de anomalias tabulares: su tamano (4.179 parametros) permite ejecutar experimentos completos en portatil y en CPU en milisegundos, util para docencia y pruebas de concepto.
- Generacion de conjuntos de datos etiquetados: las alarmas del modelo sobre BATADAL pueden usarse como pseudoetiquetas para entrenar o evaluar clasificadores supervisados mas complejos.
- Integracion en pipelines de evaluacion de ciberseguridad industrial: el script de inferencia del model card (carga de `config.json`, `model.safetensors` y calculo de `reconstruction_error`) se puede insertar en un arnes de pruebas que compare detectores bajo distintos escenarios de ataque.
- Referencia de calibracion de umbrales: el percentil 99,5 sobre validacion limpia sirve como metodologia reproducible para fijar tasas de falsa alarma del 1 % en otros detectores tabulares.

## Benchmarks y rendimiento

| BATADAL test set 1 | Valor |
|---|---|
| ROC-AUC | 0.876 |
| Recall at threshold | 0.65 |
| Precision at threshold | 0.89 |
| False-alarm rate | 1 % |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (4.179 parametros en float32 equivalen a unos 16,7 KB); el consumo real lo determina el lote de entrada, no el modelo.
- GPU recomendadas: ninguna en particular; el modelo cabe y funciona en cualquier GPU NVIDIA con PyTorch, incluida una GTX 1050 o superior, y tambien en CPU.
- Cabe en cualquier GPU de consumo y en microcontroladores o entornos embebidos por su tamano.
- Opciones de despliegue: PyTorch nativo con `safetensors.torch.load_file`, exportacion a TorchScript u ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red se espera inferencia en microsegundos por muestra en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrustFlow detector (was177) | 4.179 | 43 caracteristicas tabulares | ROC-AUC 0,876; recall 0,65; precision 0,89 en BATADAL test set 1 | MIT | Hugging Face, pesos safetensors |
| Autoencoders BATADAL de la literatura | no disponible | 43 caracteristicas tabulares | no disponible en la informacion proporcionada | no disponible | no disponible |
| Detectores clasicos (SVM, Isolation Forest) sobre BATADAL | no disponible | 43 caracteristicas tabulares | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa con alternativas concretas figura como no disponible.

## Limitaciones y advertencias

- Es una linea base de investigacion entrenada sobre una red simulada (BATADAL) y no esta pensada para plantas reales.
- Es deliberadamente vulnerable: un ataque de ocultacion de caja blanca llevado a convergencia reduce su recall de 0,65 a 0,00.
- Aprende solo "como es lo normal" y, por tanto, puede ser enganado por lecturas construidas para parecer normales.
- El umbral esta calibrado al percentil 99,5 de la validacion limpia; cambios en la distribucion de sensores o en la red invalidan esa calibracion.
- No se documentan sesgos, riesgos de alucinacion en el sentido de modelos generativos, ni soporte multilingue, porque no aplican a un detector tabular.
- La licencia MIT permite uso comercial, pero el autor advierte explicitamente de que no debe desplegarse en infraestructura critica real sin validacion adicional.
- No se documenta el tamano ni la composicion exacta del conjunto de entrenamiento, lo que dificulta evaluar la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/was177/trustflow-detector
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.24716609
- Codigo: https://github.com/Waseem177/trustflow-water
- Demo en vivo: TrustFlow Space (enlace no disponible en la informacion proporcionada)
