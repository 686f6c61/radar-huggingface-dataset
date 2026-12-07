# thomasdekerf/nafnet-orion-he

## Resumen

nafnet-orion-he es un checkpoint de inferencia publicado por thomasdekerf dentro de un benchmark de *virtual staining* (tincion virtual) en histopatologia. El modelo transforma una entrada de microscopia de fluorescencia multiplex de 17 canales (panel ORION) en una imagen RGB equivalente a la tincion hematoxilina-eosina (H&E), mediante una arquitectura NAFNet adaptada y reentrenada sobre el dataset emparejado ORION/HEMIT. No es un modelo clinico oficial del autor de la arquitectura, sino una release reproducible del benchmark.

Se trata de un modelo de imagen-a-imagen de tipo no generativo (regresion densa), con 17.115.939 parametros y un peso en safetensors de unos 0,1 GB. La entrada es un tensor de 17 canales normalizado a float32 dividiendo entre 255, con recorte central de 256x256 tras redimensionar el multiplex al lienzo H&E registrado; la salida es una imagen RGB H&E en FP32.

Su relevancia es acotada pero concreta: ofrece un paquete de inferencia autocontenido (codigo, pesos y CLI) con contrato de entrada/salida documentado y evidencia de validacion, pensado para reproducibilidad de software y experimentacion en tincion virtual, no para diagnostico. El checkpoint se selecciono sobre validacion completa y los resultados de test se reportan por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (image-to-image, red convolucional con bloques sin activacion no lineal), adaptada al dataset ORION/HEMIT |
| Parametros totales | 17.115.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32 en safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BSD-3-Clause (pesos); licencia propia del loader/CLI en LOADER_LICENSE.txt; codigo en model_code/ conserva su licencia upstream |
| Formato de pesos | safetensors (incluye estado completo de inferencia: estadisticas BatchNorm y buffers de atencion) |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una arquitectura convolucional para restauracion de imagen que elimina las funciones de activacion no lineales de los bloques, sustituyendolas por operaciones simples (multiplicacion elemento a elemento, atencion simplificada) para reducir coste computacional manteniendo capacidad. En esta release la arquitectura publicada se adapto y entreno especificamente para el dataset emparejado ORION/HEMIT del benchmark de tincion virtual.

El entrenamiento se realizo sobre pares multiplex de 17 canales y su correspondiente H&E registrado. El checkpoint se selecciono sobre validacion completa (12.402 teselas); los resultados de test no participaron en la eleccion de la release. No se documentan en la informacion disponible el numero de tokens/pasos, la composicion exacta del dataset ni si hubo tecnicas de refinamiento tipo RLHF (no aplicable en vision). La inferencia usa CPU por defecto y admite `--device cuda` con una GPU compatible; el forward FP32 devuelve el resultado sin modificar, con una version recortada a [0,1] y una `.raw.npy` sin tocar. Se reporta una comprobacion de equivalencia bit a bit entre el forward nativo con fuente congelada y el paquete compacto en CPU sobre entradas aleatorias, estructuradas y reales en el entorno registrado.

## Capacidades

- Traduccion imagen-a-imagen: convierte fluorescencia multiplex de 17 canales (panel ORION) en una imagen RGB H&E.
- Contrato de entrada estricto: 17 canales segun `config.json`, valores convertidos a float32/255, sin normalizacion por imagen.
- Geometria controlada: redimensionado del multiplex al lienzo H&E registrado, recorte central de 256x256.
- Salida RGB en orden R/G/B con activacion nativa del modelo, en FP32.
- Inferencia por CLI (`predict.py`) y por API Python (`load_model`, `prepare_array`, `predict_tensor`).
- Salidas auxiliares: `.npy` HWC float32 recortado a [0,1], `.raw.npy` sin modificar, metadatos de geometria y PNG RGB opcional a escala fija.
- Ejecucion en CPU por defecto y en GPU CUDA compatible bajo demanda.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo puramente visual.

## Casos de uso

- Reproduccion de experimentos de tincion virtual: ejecutar el pipeline completo con `predict.py` sobre teselas multiplex y comparar con las metricas publicadas (LPIPS, SSIM, PSNR) para validar resultados de terceros.
- Investigacion en histopatologia computacional: generar H&E sintetico a partir de paneles ORION para estudiar la relacion entre marcadores multiplex y morfologia H&E sin necesidad de tincion fisica.
- Desarrollo de pipelines de imagen medica: integrar `predict_tensor` en un flujo Python que reciba tensores de 17 canales y produzca RGB para etapas posteriores de analisis o visualizacion.
- Benchmarking de arquitecturas de restauracion: usar NAFNet como linea base en tareas de traduccion entre modalidades de imagen, comparando contra otras arquitecturas del mismo benchmark.
- Docencia y formacion tecnica: el paquete autocontenido (sin token de acceso ni descarga obligatoria de pesos) facilita demostraciones de tincion virtual en entornos controlados.
- Validacion de infraestructura de inferencia: al ser un modelo pequeno (17,1 M parametros, ~0,1 GB) sirve para probar cadenas de despliegue CPU/GPU, formatos safetensors y verificaciones de reproducibilidad bit a bit.
- Generacion de fixtures y datos sinteticos para tests: producir pares multiplex/H&E reproducibles para pruebas de software de visualizacion o registro de imagenes.

## Benchmarks y rendimiento

Resultados de validacion completa reportados en la model card (12.402 teselas):

| Metrica | Valor |
|---|---|
| LPIPS (menor es mejor) | 0,393051 |
| SSIM (mayor es mejor) | 0,602017 |
| PSNR dB (mayor es mejor) | 23,3819 |

La model card indica que los resultados de TEST se reportan por separado y no se usaron para seleccionar la release, pero no se incluyen cifras de test en la informacion disponible. No se han publicado comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; con 17,1 M parametros en FP32 (unos 68 MB de pesos) mas buffers, la inferencia cabe en cualquier GPU moderna con margen amplio. No se dispone de cifra oficial de VRAM pico.
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual e incluso en iGPU o CPU.
- Opciones de despliegue: paquete propio con `predict.py` e `inference.py`; inferencia en CPU por defecto o `--device cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano de entrada efectivo (256x256) y el reducido numero de parametros sugieren latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| nafnet-orion-he | 17,1 M | imagen 17 canales, recorte 256x256 | BSD-3-Clause | Hugging Face |
| NAFNet original (megvii-research) | no disponible | restauracion de imagen general | licencia upstream | GitHub |
| Otros modelos del benchmark de tincion virtual | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados comparativos numericos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- No validado para diagnostico, decision clinica ni uso en escaneres, tinciones o poblaciones de pacientes distintos a los del dataset.
- Los pesos son especificos de marcador: no deben sustituirse por los de otro marcador.
- El panel de fluorescencia debe seguir `config.json` exactamente (17 canales ORION); un panel arbitrario no es intercambiable.
- Requiere proporcionar altura y anchura del lienzo H&E registrado; un recorte o redimensionado incorrecto altera la salida.
- Las imagenes de la galeria son fixtures de software comprimidos; no validan precision biologica ni gradacion de marcadores.
- No se incluyen optimizador, scheduler, identificadores de pacientes, manifiestos ni imagenes de tejido en la release.
- Riesgo de sesgo ligado a la distribucion del dataset de entrenamiento (no documentada en detalle); no se reportan analisis de sesgo.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si de artefactos o morfologia irreal en la H&E sintetico fuera de la distribucion de entrenamiento.
- Uso comercial permitido bajo BSD-3-Clause con obligacion de conservar avisos y atribucion de datos; el codigo en `model_code/` mantiene su licencia upstream y esta no prevalece sobre las condiciones de pesos o dataset.
- La cualificacion de adecuacion del schedule nativo posterior no se afirma para esta ejecucion historica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/nafnet-orion-he
- Paper de la arquitectura NAFNet: https://arxiv.org/abs/2204.04676
- Implementacion original: https://github.com/megvii-research/NAFNet
- Dataset ORION/HEMIT: https://zenodo.org/records/15340874
- Benchmark de tincion virtual: https://thomasdekerf.github.io/virtual-staining-benchmark/
