# VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF

## Resumen

Ternary Vaachas 1.0 30B es una cuantizacion ternaria propietaria del modelo Muse Glimmer 1.5 30B de meta-models, publicada por VaachasLabs el 25 de diciembre de 2026 bajo licencia vaachas-open-weights-license. Transforma todos los pesos de atencion y MLP en un formato ternario comprimido de 13,1 GB (frente a los aproximadamente 56 GB del donante en BF16), mientras mantiene la torre de vision en BF16 completo. El objetivo es claro: hacer que un modelo de 27,9B de parametros de lenguaje mas 1,9B de vision quepa en una unica GPU de consumo NVIDIA de 16 GB (texto) o 24 GB (multimodal).

La relevancia no esta solo en la compresion: la model card reporta retencion media del 98% en una suite de cinco tareas de generacion de opcion multiple y paridad practica con el donante BF16 en matematicas (96,0% frente a 96,5% en GSM8K) y en tool calling (79/100 simple y 65/100 en multiples en BFCL-live). El coste de esta ganancia es una dependencia dura de un runtime propietario: los pesos usan un layout ternario comprimido que llama.cpp estandar, LM Studio, Ollama y los runners GGUF genericos no pueden cargar, pese al tag `gguf` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Muse Glimmer 1.5), sin datos adicionales de detalle |
| Parametros totales | 27,9B de lenguaje + 1,9B de vision (27.854.794.240 en metadatos del Hub) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1M tokens de arquitectura; 16k por defecto en GPU en el quickstart |
| Tipos de cuantizacion | Ternaria propietaria comprimida (atencion y MLP); torre de vision en BF16; proyector de vision de 3,85 GB en variante multimodal |
| Idiomas soportados | No disponible |
| Licencia | vaachas-open-weights-license (licencia "other" en el Hub) |
| Formato de pesos | Etiquetado como GGUF, pero con layout ternario comprimido propio; repo de 19,9 GB (pesos principales de 13,1 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Muse Glimmer 1.5 30B, un donante disenado por meta-models para trabajo agentico y de codigo. VaachasLabs convierte todos los pesos de atencion y MLP a un formato ternario comprimido propietario y mantiene la torre de vision sin cuantizar, en BF16. El resultado declara una arquitectura de hasta 1M de tokens que hereda del donante, aunque el quickstart fija 16k de contexto por defecto en GPU. No se dispone de detalles sobre tablas de calor de capas, proporciones de cuantizacion ni codigos de correccion.

No hay informacion publica sobre el proceso de entrenamiento del donante ni sobre calibracion o post-entrenamiento especificos de la version ternaria. Lo que si se documenta es el metodo de evaluacion: todas las comparaciones son pareadas contra el donante BF16 pasando por el mismo harness. La unica innovacion tecnica destacada es la propia codificacion ternaria comprimida, que exige el runtime Vaachas; como opcion de rendimiento, el runtime soporta decodificacion especulativa mediante cache de n-gramas (`--spec ngram`), con una aceleracion medida de aproximadamente 1,4x en tareas repetitivas de codigo y agentes, sin memoria adicional y a costa de variar la formulacion de salida entre ejecuciones.

## Capacidades

- Generacion de texto general y conversacion multi-turno, con modo de pensamiento y niveles de esfuerzo low/high/xhigh; razonamiento en cadenas coherentes de mas de 1500 tokens en todos los niveles.
- Razonamiento numerico y matematico: 96,0% en GSM8K frente al donante BF16.
- Generacion de codigo evaluada en LiveCodeBench v6 (100 casos mas recientes): 47,0% de problemas resueltos exactamente.
- Tool calling y function calling nativos, validados de extremo a extremo en el canal de herramientas desplegado (BFCL-live: 79/100 simple y 65/100 en multiples).
- Soporte para agentes y razonamiento multi-paso; el runtime expone una API compatible con OpenAI.
- Capacidades multimodales: entrada de imagen mediante la variante `--mm` (proyector de vision de 3,85 GB); en sondas controladas de OCR, conteo y lectura de graficos el resultado coincide exactamente con el donante BF16.
- Multilingue: no disponible en la informacion proporcionada.
- Etiquetas think para el modo de razonamiento (heredado del diseno del donante).

## Casos de uso

- Agentes de codigo en estaciones de trabajo locales: el modelo combina 47,0% en LiveCodeBench v6 con tool calling nativo y decodificacion especulativa n-gram (aproximadamente 1,4x en rutinas repetitivas), por lo que encaja en editores tipo agente sin salir de una GPU de 16 GB.
- Automatizacion de acciones via function calling: los resultados de BFCL-live (79/100 simple, 65/100 multiples) permiten construirlo como planificador de llamadas a APIs internas desplegado en un servidor o incluso en portatil con GPU NVIDIA.
- Analisis de documentos con imagenes: con `--mm`, la torre de vision en BF16 procesa OCR, conteo y graficos manteniendo la calidad del donante; la validacion es en CUDA, por lo que conviene usarlo en servidor o estacion con GPU.
- Asistente local de razonamiento matematico: el 96,0% en GSM8K a eficiencia numerica del BF16 lo hace apto para tutoria o resolucion de problemas en informes financieros y operaciones con coste predecible en una GPU de consumo.
- Chat de atencion al cliente o soporte tecnico multi-turno: la arquitectura soporta hasta 1M de tokens (16k por defecto en el despliegue recomendado), suficiente para conversaciones largas con historial, y la API compatible con OpenAI facilita integrarlo con frameworks existentes.
- Procesamiento por lotes en servidor sin GPU de datacenter: la ruta CPU validada en Linux permite ejecutar el modelo cuando no hay NVIDIA disponible (AMD e Intel no estan soportados todavia), util para pruebas, CI o despliegues internos modestos.
- Aplicaciones on-device o de borde con privacidad estricta: al caber texto-only en 16 GB de VRAM y existir un script de instalacion para Apple Silicon (experimental), sirve para procesar datos sensibles en la propia estacion sin enviarlos a la nube.

## Benchmarks y rendimiento

Todas las cifras son comparaciones pareadas contra el donante Muse Glimmer 1.5 BF16 con el mismo harness y presupuesto de generacion (maximo 8192 tokens de respuesta, esfuerzo xhigh salvo indicacion). Mayor es mejor.

| Benchmark | Metrica | Vaachas Ternario 30B (13,1 GB) | Donante BF16 |
|---|---|---:|---:|
| GSM8K | precision | 96,0 | 96,5 |
| BFCL-live simple n=100 | exactitud AST estricta | 79,0 | 77,0 |
| BFCL-live multiple n=100 | exactitud AST estricta | 65,0 | 63,0 |
| LiveCodeBench v6 latest-100 | problemas resueltos exactos | 47,0 | 48,0 |
| Suite amplia generacion-MC (5 tareas) | retencion media de puntuacion | ~98% (delta medio -1,5 puntos) | linea base |

Las dos diferencias positivas en BFCL (79 frente a 77 y 65 frente a 63 sobre n=100) el propio autor las califica de ruido de muestra pequena, no de mejora por compresion. No hay resultados publicados de comparacion con modelos de terceros, y la model card explica que no mezcla cifras publicas de competidores por usar harnesses y presupuestos distintos. Tampoco hay cobertura completa de benchmarks de vision: solo sondas controladas.

## Requisitos de hardware

- VRAM estimada: texto-only cabe en 16 GB (pesos de 13,1 GB); la variante multimodal con proyector de 3,85 GB necesita 24 GB. El quickstart activa automaticamente la GPU NVIDIA si detecta 15 GB o mas de VRAM; en caso contrario usa la ruta CPU validada.
- GPU recomendadas: cualquier NVIDIA con 16 GB para texto y 24 GB para multimodal; la vision esta validada en CUDA. En Apple Silicon existe runtime Metal precompilado (macOS 15+) pero es experimental y no se ha validado en hardware M1-M4 real. AMD e Intel no estan soportados.
- Opciones de despliegue: solo el runtime Vaachas (script de quickstart para Linux, macOS Apple Silicon y WSL2 en Windows, con script PowerShell para Windows). llama.cpp estandar, LM Studio, Ollama y los runners GGUF genericos no pueden cargarlo por el layout ternario propietario. El runtime expone una API compatible con OpenAI en `http://127.0.0.1:8080` y una interfaz de chat.
- Throughput y latencia: no se publican cifras absolutas; el unico dato es la aceleracion de aproximadamente 1,4x con decodificacion especulativa n-gram en cargas repetitivas de un usuario, sin coste de memoria adicional.
- Ruta CPU: validada en Linux para entornos sin GPU NVIDIA; permite ejecutar el modelo en hardware de solo CPU, aunque sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Vaachas 1.0 30B | 27,9B + 1,9B vision | 1M de arquitectura, 16k por defecto | GSM8K 96,0; LCB v6 47,0; BFCL-live 79/65 (canal propio) | vaachas-open-weights-license | Solo runtime Vaachas |
| Muse Glimmer 1.5 30B (donante BF16) | 30B totales | No disponible | GSM8K 96,5; LCB v6 48,0; BFCL-live 77/63 | No disponible | No disponible |
| Construcciones oficiales NVFP4/INT4 del donante | 30B | No disponible | No disponible | No disponible | Solo runtimes especificos de fabricante (Blackwell NVFP4, INT4 de Apple/proveedor) |

La model card menciona explicitamente las builds oficiales NVFP4 e INT4 del donante como alternativas, pero rechaza compararlas por dirigirse a runtimes de proveedor distintos al ecosistema GGUF de consumo que este modelo atiende. No hay otros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Dependencia total del runtime Vaachas: los pesos no cargan en llama.cpp, Ollama, LM Studio ni runners GGUF genericos, pese al tag `gguf`. La integracion en produccion obliga a desplegar ese runtime propietario.
- Licencia vaachas-open-weights-license (etiquetada como "other" y con fichero LICENSE.md): las condiciones de uso comercial no se detallan en la informacion disponible y deben revisarse antes de produccion.
- Soporte de plataformas limitado: sin AMD, sin Intel; ruta Apple Silicon experimental y no validada en M1-M4; la multimodalidad esta validada solo en CUDA.
- Riesgo de alucinacion comun a los modelos de lenguaje; la model card no publica estudios de calibracion ni tasas de alucinacion. Las diferencias de BFCL son pequenas y el propio autor advierte que pueden ser ruido.
- Cobertura de evaluacion de vision incompleta: solo sondas controladas de OCR, conteo y lectura de graficos, sin benchmarks formales.
- Contexto: aunque se anuncia arquitectura de 1M tokens, el despliegue por defecto trabaja con 16k; no hay datos sobre calidad mas alla de ese limite.
- La decodificacion especulativa n-gram puede alterar la formulacion de salida entre ejecuciones, algo a tener en cuenta si necesitas salidas deterministas.
- Perplejidad y metricas de calidad fuera de las tareas reportadas no disponibles; los resultados de terceros no se incluyen por diferencias de harness.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF
- Runtime Vaachas y quickstart: https://huggingface.co/VaachasLabs/vaachas-runtime
- Script de instalacion Linux/macOS/WSL: https://huggingface.co/VaachasLabs/vaachas-runtime/resolve/main/vaachas-quickstart.sh
- Script de instalacion Windows PowerShell: https://huggingface.co/VaachasLabs/vaachas-runtime/resolve/main/vaachas-quickstart.ps1
- Modelo donante: meta-models/Muse-Glimmer-1.5-30B (no se proporciono URL directa en la informacion disponible)
