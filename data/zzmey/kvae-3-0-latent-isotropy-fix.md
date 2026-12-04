# zZmey/KVAE-3.0-Latent-Isotropy-Fix

## Resumen

KVAE-3.0 Latent Isotropy Fix es un modulo de preprocesado de latentes desarrollado por Alexey Samosadov (usuario `zZmey` en Hugging Face) que corrige un problema estructural de covarianza en los latentes de 128 canales de los modelos KVAE-3D-3.0 (video) y KVAE-Audio-Stereo (audio estereo a 48 kHz) de kandinskylab. No es un modelo generativo en si, sino un `nn.Module` de PyTorch (`LatentIsotropyConditioner`) que se inserta entre el encoder VAE congelado y el DiT o el entrenamiento por flow matching, y de nuevo entre el muestreo del DiT y el decoder VAE congelado.

El problema que resuelve es concreto: incluso con la normalizacion por canal integrada (`use_latent_norm=True`), los latentes de 128 canales de KVAE presentan un numero de condicion de la matriz de covarianza de 4.545,8 en video y 241,5 en audio, con un 96,80 % y un 77,42 % de la energia de covarianza concentrada fuera de la diagonal. En flow matching, donde el objetivo de velocidad MSE asume que el latente inicial esta bien condicionado respecto a ruido gaussiano isotropo, esto provoca que los gradientes se concentren en unas pocas direcciones dominantes y que el resto entrene deficientemente. El modulo aplica una transformacion lineal invertible exacta que reduce el numero de condicion a 1,40 (video) y 1,27 (audio) sin reentrenar el VAE.

La relevancia actual del modulo esta ligada al paso de 64 a 128 canales en los DiT acoplados a KVAE: es precisamente en esa configuracion donde la anisotropia de latentes degrada la convergencia. El modulo es ligero (menos de 150 lineas, solo `torch`, sin dependencias extra), guarda unos 130 KB de buffers calibrados y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de acondicionamiento lineal sobre latentes: ZCA whitening con damping mediano mas rotacion ortogonal Walsh-Hadamard determinista |
| Parametros totales | No disponible (matrices de calibracion de 128x128, aproximadamente 130 KB en `state_dict`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (opera sobre tensores de latentes, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible (modulo en punto flotante; el README no documenta cuantizacion) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `state_dict` de PyTorch (`.pt`) con buffers de 128x128; codigo fuente en `.py` |

## Arquitectura y entrenamiento

El modulo implementa una unica transformacion lineal invertible exacta entre el VAE congelado y el pipeline de difusion. Consta de dos etapas. La primera es un blanqueado ZCA con amortiguamiento mediano: se calcula la inversa de la raiz de la covarianza regularizada usando `eps = damp_median_ratio * median(eigvals)` con valor por defecto 0,05, en lugar de un amortiguamiento basado en la media, de forma que entre 3 y 10 autovalores atipicos no sobrerregularizan los ejes mayoritarios y los ejes casi nulos no amplifican ruido. La segunda es un esparcido ortogonal determinista mediante Walsh-Hadamard (`Q = H_128 * diag(s)`), que reparte la energia de forma uniforme y suprime la curtosis y los valores atipicos por canal sin alterar la identidad de la covarianza.

El modulo no entrena pesos del VAE ni del DiT: se calibra una sola vez sobre un lote representativo de latentes KVAE (el README sugiere entre 500 y 1000 clips del conjunto de entrenamiento) y expone `encode_latent` y `decode_latent`, que cumplen `decode_latent(encode_latent(z)) == z` con un error absoluto maximo en `fp64` del orden de 1e-7. Soporta tanto el formato channel-last (`..., 128`) como el channel-first de PyTorch (`N, 128, T, H, W` y `N, 128, L`). No hay RLHF, DPO ni datos de entrenamiento en el sentido habitual: la calibracion es puramente estadistica sobre latentes.

## Capacidades

- Reduccion del numero de condicion de la covarianza de latentes de 4.545,8 a 1,40 en KVAE-3D-3.0 (video) y de 241,5 a 1,27 en KVAE-Audio-Stereo.
- Eliminacion de la correlacion cruzada entre canales: la energia fuera de la diagonal pasa del 96,80 % al entorno de la identidad en video y del 77,42 % en audio.
- Invertibilidad exacta con error de ida y vuelta de aproximadamente 1e-7 en `fp64`, lo que permite insertarlo sin perdida de reconstruccion.
- Compatibilidad con tensores channel-first y channel-last.
- Serializacion mediante `state_dict` de PyTorch (buffers de 128x128, unos 130 KB).
- Funcionamiento sobre VAE congelados: cero pasos de reentrenamiento del encoder o del decoder.
- Integracion directa en pipelines de flow matching y DiT para video y audio estereo.
- Script de verificacion autonomo (`test_isotropy_conditioner.py`) que cubre diagnosticos de espectro, layouts, error de ida y vuelta y serializacion.

## Casos de uso

- Entrenamiento de DiT de 128 canales sobre latentes KVAE-3D-3.0: insertar el conditioner justo despues del encoder congelado para que el objetivo de velocidad del flow matching opere sobre latentes bien condicionados y los aproximadamente 120 ejes secundarios dejen de arrastrarse durante el muestreo.
- Generacion de video con KVAE-3D-3.0: aplicar `decode_latent` tras el muestreo del DiT y antes del decoder VAE para reconstruir sin cambios en los pesos del decoder, manteniendo la fidelidad del pipeline original.
- Generacion de audio estereo a 48 kHz con KVAE-Audio-Stereo: reducir el numero de condicion de 241,5 a 1,27 en los latentes de audio antes del DiT, lo que estabiliza el entrenamiento en una modalidad donde la anisotropia es menos severa que en video pero igualmente relevante.
- Investigacion sobre estabilidad de flow matching: usar el modulo como control experimental para aislar el efecto de la anisotropia de latentes frente a otras fuentes de inestabilidad en la convergencia.
- Reutilizacion de checkpoints DiT existentes: al no requerir reentrenamiento del VAE, permite adaptar pipelines ya entrenados a un espacio de latentes mejor condicionado con un coste de calibracion de un solo lote.
- Diagnostico de latentes en produccion: el script de test y las estadisticas devueltas por `fit` (`cond_before`, `off_diag_energy_before`, `cond_after`, `roundtrip_max_abs_err`) sirven para auditar la calidad del espacio latente de variantes de KVAE antes de lanzar entrenamientos largos.
- Prototipado en entornos con recursos limitados: al ser un modulo de menos de 150 lineas y solo `torch`, se puede integrar en notebooks y scripts de investigacion sin infraestructura adicional.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la informacion disponible son los diagnosticos de espectro del propio modulo, no benchmarks de generacion:

| Modelo (128 canales) | cond(Σ) antes | λ_max / λ_median | Energia fuera de diagonal | cond(Σ) despues | Error maximo ida y vuelta (fp64) | Reentrenamiento VAE |
|---|---|---|---|---|---|---|
| kandinskylab/KVAE-3D-3.0 (video) | 4.545,8 | 567,8x | 96,80 % | 1,40 | ~1e-7 | Ninguno (0 pasos) |
| kandinskylab/KVAE-Audio-Stereo (estereo 48 kHz) | 241,5 | 44,1x | 77,42 % | 1,27 | ~1e-7 | Ninguno (0 pasos) |

No se han publicado resultados de benchmarks de generacion (FVD, FAD, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable frente al VAE y al DiT; el modulo solo mantiene dos matrices de 128x128 y realiza una multiplicacion matricial por latente.
- GPU recomendadas: cualquiera compatible con PyTorch; el cuello de botella es el VAE y el DiT, no el conditioner.
- Cabe en cualquier GPU consumer, incluida una RTX 3060 o inferior, siempre que el resto del pipeline quepa.
- Opciones de despliegue: PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un modulo de latentes.
- Latencia y throughput estimados: no disponibles; el coste anadido es una transformacion lineal de 128x128 por tensor de latentes.

## Comparativa con modelos similares

| Modelo | Tipo | Canales | cond(Σ) tras correccion | Reentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KVAE-3.0 Latent Isotropy Fix (zZmey) | Modulo de acondicionamiento de latentes | 128 | 1,40 (video) / 1,27 (audio) | Ninguno | Apache-2.0 | Hugging Face |
| kandinskylab/KVAE-3D-3.0 | VAE de video | 128 | 4.545,8 sin correccion | No aplica | No disponible en la informacion | Hugging Face |
| kandinskylab/KVAE-Audio-Stereo | VAE de audio estereo | 128 | 241,5 sin correccion | No aplica | No disponible en la informacion | Hugging Face |

No se conocen en la informacion disponible otras soluciones publicadas de correccion de isotropia de latentes para KVAE con las que comparar directamente.

## Limitaciones y advertencias

- El modulo no es un modelo generativo: no produce video ni audio por si mismo, solo transforma latentes.
- La calibracion debe hacerse sobre un lote representativo de latentes del dominio de uso; una calibracion sesgada puede dejar la covarianza mal estimada.
- El amortiguamiento mediano (`damp_median_ratio`) es un hiperparametro: el valor por defecto de 0,05 esta pensado para 3 a 10 autovalores atipicos y puede no ser optimo en otras distribuciones de latentes.
- La invertibilidad exacta se garantiza en `fp64`; en `fp32` o `fp16` el error de ida y vuelta puede ser mayor y no se documenta su magnitud.
- Solo se ha validado sobre los pesos oficiales de KVAE-3D-3.0 y KVAE-Audio-Stereo; su comportamiento en otras variantes de KVAE o en latentes de distinta dimensionalidad no esta documentado.
- No hay datos publicados sobre el impacto del modulo en metricas de calidad generativa (FVD, FAD) ni sobre tiempos de convergencia medidos, solo sobre el numero de condicion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el modulo depende de los pesos base de kandinskylab, cuyas condiciones de licencia no se detallan en la informacion disponible y deben verificarse por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zZmey/KVAE-3.0-Latent-Isotropy-Fix
- Modelo base de video: https://huggingface.co/kandinskylab/KVAE-3D-3.0
- Modelo base de audio: https://huggingface.co/kandinskylab/KVAE-Audio-Stereo
