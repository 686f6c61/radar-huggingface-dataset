# origin-five-labs/accent-coach-phonemes

## Resumen

Accent Coach phonemes es una conversión a Core ML del modelo `Peacockery/hubert-base-phoneme-en`, un HuBERT-base con cabecera CTC entrenado para reconocimiento de fonemas del inglés sobre el inventario ARPAbet de 39 fonemas. Lo publica el usuario origin-five-labs y su propósito es permitir el reconocimiento fonémico en dispositivo (on-device), sin depender de servidores, en aplicaciones de corrección de acento y pronunciación.

La relevancia del modelo no está en el entrenamiento (los pesos son los originales, no se ha reentrenado nada) sino en el empaquetado: se distribuye como un paquete `.mlpackage` de 95 MB con pesos cuantizados a 8 bits, listo para ejecutarse en el runtime de Core ML de Apple sobre CPU. Según las notas del autor, el 99,4 % de las tramas coinciden con el fonema más probable del modelo original, lo que indica una degradación mínima por la cuantización.

Es un modelo pequeño y especializado: no genera texto ni razona, únicamente transforma audio de 16 kHz en log-probabilidades por trama sobre 43 identificadores (39 fonemas, `[UNK]` y el blank de CTC). Su utilidad práctica es servir como componente de un pipeline mayor de análisis de pronunciación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-base con cabecera CTC (transformer encoder + clasificador lineal CTC) |
| Parametros totales | no disponible (HuBERT-base, del orden de 95 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio de 8.000 a 480.000 muestras a 16 kHz (0,5 s a 30 s) |
| Tipos de cuantizacion | pesos a 8 bits (Core ML); sin otras variantes publicadas |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (no se publican safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es `Peacockery/hubert-base-phoneme-en`: un encoder HuBERT-base (transformer sobre representaciones acústicas auto-supervisadas) al que se añade una cabeza CTC que clasifica cada trama en uno de los 39 fonemas ARPAbet, más `[UNK]` y el token blank de CTC. HuBERT se preentrena de forma auto-supervisada con objetivos de predicción de unidades ocultas tipo clustering; la versión fonémica se ajusta después con datos etiquetados a nivel de fonema. El autor de esta conversión no aporta detalles sobre el dataset de ajuste, el número de tokens de audio ni si hubo técnicas de aumento de datos.

La innovación de esta ficha es puramente de despliegue: conversión a Core ML con cuantización de pesos a 8 bits y validación empírica contra el original. El autor documenta que el modelo debe ejecutarse con `cpuOnly`, ya que al habilitar el Neural Engine no completaba la carga en un iPhone 15 Pro Max ni en un Mac, y la ruta GPU del simulador de iOS devolvía valores incorrectos. Con esa configuración, en un iPhone 15 Pro Max carga en unos 0,4 s y puntúa una toma de 1,4 s en unos 40 ms. El script `v1/convert.py` del repo documenta el proceso de conversión.

## Capacidades

- Reconocimiento de fonemas del inglés: emite log-probabilidades por trama sobre 39 fonemas ARPAbet más `[UNK]` y blank CTC.
- Alineamiento temporal implícito: al ser CTC, permite derivar la secuencia de fonemas y su localización temporal mediante decodificación (greedy o beam search).
- Procesamiento de audio en dispositivo: entrada `[1, n]` float32, 16 kHz mono, normalizada a media cero y varianza unitaria, entre 8.000 y 480.000 muestras.
- No soporta generación de texto, tool calling, agentes, visión, audio de salida ni capacidades multilingües más allá del inglés.
- No es un modelo conversacional ni de razonamiento: es un extractor de características fonéticas.

## Casos de uso

- Corrección de acento y pronunciación: la aplicación captura una frase del usuario, la normaliza y la pasa al modelo; comparando la secuencia de fonemas decodificada con la esperada se pueden señalar fonemas mal pronunciados y ofrecer retroalimentación específica por sonido.
- Entrenamiento de idiomas en apps móviles sin conexión: al ejecutarse en Core ML sobre CPU con 95 MB, cabe en el binario de una app iOS y funciona sin red, lo que es adecuado para ejercicios de repetición con privacidad total del audio.
- Evaluación de fluidez y ritmo: las marcas temporales de las tramas permiten estimar duraciones fonémicas y detectar alargamientos o elisiones en habla de aprendices.
- Herramienta de anotación asistida: preetiquetar corpus de audio con fonemas para revisión humana, acelerando la creación de datasets de pronunciación.
- Investigación en fonética computacional: obtener una capa fonémica alineada con el audio como característica intermedia para estudios de variación acentual o análisis contrastivo.
- Filtrado y control de calidad en pipelines de datos de voz: detectar grabaciones con pronunciación atípica o ruido comparando la confianza media de las log-probabilidades emitidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es la concordancia del 99,4 % de tramas con el fonema más probable del modelo original, además de las cifras de latencia en iPhone 15 Pro Max (carga ~0,4 s, inferencia ~40 ms para 1,4 s de audio).

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo corre en CPU mediante Core ML. El paquete ocupa 95 MB en disco y su huella en memoria es del mismo orden.
- GPU recomendadas: ninguna; de hecho el autor desaconseja el Neural Engine y la ruta GPU del simulador por fallos de carga y resultados incorrectos. Configuración validada: `cpuOnly`.
- Cabe en hardware de consumo: sí, en iPhone 15 Pro Max (validado por el autor) y presumiblemente en Macs y iPads recientes con Core ML. No hay datos de otros dispositivos.
- Opciones de despliegue: runtime Core ML de Apple (`.mlpackage`). No se publican pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente a este repo; para esos entornos habría que partir del modelo base `Peacockery/hubert-base-phoneme-en`.
- Latencia y throughput: ~40 ms para una toma de 1,4 s en iPhone 15 Pro Max (CPU), según el autor. No hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| origin-five-labs/accent-coach-phonemes | ~95 M (no confirmado) | audio 0,5-30 s a 16 kHz | en | Apache 2.0 | Core ML 8-bit | Conversion on-device, sin reentrenar |
| Peacockery/hubert-base-phoneme-en | ~95 M (no confirmado) | audio variable | en | Apache 2.0 | safetensors (presumible) | Modelo original del que deriva |
| Wav2Vec2 / HuBERT base fonemicos de la comunidad | ~95 M | audio variable | en | variable (a menudo Apache/MIT) | PyTorch | Alternativas en servidor, no optimizadas para movil |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas ni variantes acentuales fuera del inventario ARPAbet.
- Es un modelo acústico-fonético, no un sistema de evaluación de pronunciación completo; requiere lógica externa (comparación con transcripción de referencia, umbrales, decodificación) para producir retroalimentación útil.
- Riesgo de errores en audio ruidoso, solapamiento de hablantes o entradas fuera de la normalización esperada (media cero, varianza unitaria); el autor no documenta métricas de robustez.
- La cuantización a 8 bits introduce una discrepancia del 0,6 % de tramas frente al original; en aplicaciones sensibles conviene validar contra el modelo base.
- Restricciones de plataforma: el paquete Core ML solo se ejecuta en el ecosistema Apple; el Neural Engine y la ruta GPU del simulador están descartados por fallos documentados.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/origin-five-labs/accent-coach-phonemes
- Modelo base: https://huggingface.co/Peacockery/hubert-base-phoneme-en
- Script de conversión: `v1/convert.py` dentro del repositorio del modelo
