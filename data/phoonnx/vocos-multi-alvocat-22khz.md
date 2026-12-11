# Phoonnx/vocos-multi-alvocat-22khz

## Resumen

`vocos-multi-alvocat-22khz` es un vocoder neuronal, es decir, un modelo que transforma espectrogramas en forma de onda de audio, empaquetado en formato ONNX para la librería de síntesis de voz `phoonnx`. El modelo original es `projecte-aina/alvocat-vocos-22khz`, desarrollado por Projecte AINA (el proyecto de tecnologías del lenguaje del gobierno catalán), y este repositorio lo redistribuye Phoonnx con el objetivo de integrarlo en su pipeline de TTS.

Su función dentro de una arquitectura de dos etapas es la fase final: recibe la salida de un modelo acústico (un espectrograma mel) y la convierte en audio muestreado a 22 kHz. En concreto, la model card lo vincula al modelo acústico `matcha-ca-multispeaker_acoustic-espeak` para construir una voz catalana multispeaker.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un sistema TTS completo, sino un componente de inferencia especializado. Su interés práctico reside en que permite desplegar TTS catalán en producción mediante ONNX Runtime, sin depender de PyTorch, y en que su licencia upstream es `cc-by-nc-4.0`, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder neuronal basado en Vocos (reconstrucción ISTFT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | catalán (`ca`); la model card menciona `en` en los metadatos del repo |
| Licencia | `other` en este repo; upstream `cc-by-nc-4.0` |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 22 kHz |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (ONNX Runtime) |
| Pipeline | text-to-speech |
| Modelo acustico asociado | `matcha-ca-multispeaker_acoustic-espeak` |

## Arquitectura y entrenamiento

El modelo se basa en Vocos, una arquitectura de vocoder que sustituye la generación de forma de onda en el dominio temporal por una predicción en el dominio de la frecuencia seguida de una transformada inversa de Fourier de corto plazo (ISTFT). Esta aproximación reduce el coste computacional frente a vocoders autoregresivos o basados en difusión, y es la razón por la que el modelo se distribuye en ONNX con un tamaño de repositorio de solo 0,1 GB.

La model card no aporta información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si hubo ajuste fino con criterios perceptuales (por ejemplo, pérdidas adversarias o discriminadores multiperiodo). Tampoco detalla la configuración interna de capas o canales. Todo ello debe considerarse no disponible en la información proporcionada. El modelo acústico que lo alimenta, `matcha-ca-multispeaker_acoustic-espeak`, emplea fonemización mediante eSpeak, lo que condiciona la calidad del espectrograma de entrada.

## Capacidades

- Conversión de espectrogramas mel en forma de onda de audio a 22 kHz.
- Integración directa en pipelines TTS de dos etapas (acústico + vocoder) mediante la librería phoonnx.
- Soporte multispeaker heredado del modelo acústico asociado.
- Ejecución en ONNX Runtime, sin dependencia de PyTorch en tiempo de inferencia.
- Descarga y gestión automática por parte de phoonnx al seleccionar la voz correspondiente.
- No realiza síntesis de texto a audio por sí mismo: requiere un modelo acústico previo.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de texto.

## Casos de uso

- Síntesis de voz catalana en producción: combinado con `matcha-ca-multispeaker_acoustic-espeak`, permite generar audio a partir de texto en catalán dentro de un pipeline de dos etapas gestionado por phoonnx.
- Asistentes de voz embebidos: al distribuirse en ONNX con un tamaño de 0,1 GB, puede desplegarse en entornos con recursos limitados donde no es viable cargar un stack completo de PyTorch.
- Lectura de contenido en catalán: integración en lectores de pantalla o sistemas de accesibilidad que necesiten convertir texto a voz en esta lengua.
- Generación de audiolibros y contenido narrado: el soporte multispeaker del modelo acústico asociado permite alternar voces en una misma producción.
- Integración en OpenVoiceOS (OVOS): la model card indica explícitamente que phoonnx ejecuta el modelo tanto en Python como en OVOS, lo que facilita su uso en asistentes domésticos de código abierto.
- Evaluación y prototipado de vocoders: sirve como referencia para comparar la calidad de Vocos frente a otros vocoders (HiFi-GAN, BigVGAN) en el mismo conjunto de espectrogramas.
- Pipelines de investigación en TTS catalán: al ser un componente aislado, permite sustituir el vocoder manteniendo el modelo acústico y medir el impacto en calidad perceptual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, MCD, PESQ) ni comparaciones con otros vocoders.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; dado el tamaño del repositorio (0,1 GB), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no requiere una GPU de datacenter.
- Cabe en GPU consumer: sí, con margen amplio.
- Despliegue: ONNX Runtime a través de la librería phoonnx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| `Phoonnx/vocos-multi-alvocat-22khz` | Vocoder Vocos | 22 kHz | ONNX | `other` (upstream `cc-by-nc-4.0`) | ca |
| `projecte-aina/alvocat-vocos-22khz` | Vocoder Vocos (upstream) | 22 kHz | no disponible | `cc-by-nc-4.0` | ca |
| HiFi-GAN | Vocoder GAN | 22,05 kHz (configuración habitual) | PyTorch | varía según implementación | no aplica |
| BigVGAN | Vocoder GAN | 24 kHz (configuración habitual) | PyTorch | MIT (implementación de referencia) | no aplica |

La comparación con HiFi-GAN y BigVGAN es orientativa: no se dispone de métricas de calidad que permitan establecer una jerarquía objetiva entre ellos y este modelo. La diferencia principal es de licencia y de formato: este vocoder es el único de la tabla que se distribuye en ONNX y con licencia no comercial explícita.

## Limitaciones y advertencias

- Licencia no comercial: el modelo upstream declara `cc-by-nc-4.0`, lo que impide el uso comercial sin autorización expresa. El repo de Phoonnx indica `other`, pero remite a la licencia upstream.
- No es un modelo TTS completo: sin un modelo acústico compatible no produce audio a partir de texto.
- Cobertura lingüística limitada al catalán en la práctica; el tag `en` de los metadatos no está respaldado por la model card.
- Dependencia de eSpeak para la fonemización del modelo acústico asociado, lo que puede introducir errores en palabras fuera del léxico o en nombres propios.
- Sin datos publicados sobre sesgos, robustez ante ruido en el espectrograma de entrada o comportamiento con hablantes no vistos.
- Riesgo de artefactos audibles si el espectrograma de entrada se aleja de la distribución de entrenamiento del vocoder.
- Ausencia de benchmarks y de documentación sobre el entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopción muy reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vocos-multi-alvocat-22khz
- Modelo upstream: https://huggingface.co/projecte-aina/alvocat-vocos-22khz
- Modelo acústico asociado: https://huggingface.co/Phoonnx/matcha-ca-multispeaker_acoustic-espeak
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemizadores): https://github.com/TigreGotico/scriptconv
- Colección de vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Voz OpenVoiceOS asociada: https://huggingface.co/OpenVoiceOS/matxa-cat-multispeaker-vocos-2stage
