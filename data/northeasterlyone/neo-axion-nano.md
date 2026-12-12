# northeasterlyone/neo-axion-nano

## Resumen

Neo Axion Nano es un modelo text-to-speech (TTS) en turco desarrollado por Northeasterly One, diseñado para ejecutarse en dispositivos de recursos muy limitados. Con solo 5,1 millones de parámetros, es el modelo de voz más pequeño de la familia Neo Axion y está pensado para funcionar en telefonos, ordenadores antiguos o incluso un unico nucleo de CPU. Genera audio a 24 kHz con tres estilos de habla (normal, alegre y energico).

El modelo resuelve el problema de sintesis de voz en entornos sin GPU: el autor reporta una velocidad de aproximadamente 44 veces tiempo real con dos hilos de CPU en fp32. La normalizacion de texto y la conversion grafema-fonema son basadas en reglas (NeoNorm y NeoG2P), sin redes neuronales, lo que permite leer correctamente numeros, horas, fechas, monedas y abreviaturas en turco.

Es relevante ahora por su enfoque en eficiencia extrema y porque todos los pesos se entrenaron desde cero, sin reutilizar pesos de terceros. Se distribuye bajo la licencia Neo Axion OpenRAIL-M 1.0, que permite uso comercial con atribucion y prohibe el uso malicioso. El propio autor lo marca como version temprana con una limitacion conocida: la melodia (entonacion) es mas plana que la de su modelo mayor, Neo Axion 15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt para codificador de fonemas y decodificador mel, atencion de corta distancia, flujo de coincidencia (flow matching) a nivel de fonema para prosodia, vocoder iSTFT tipo Vocos |
| Parametros totales | 5.116.388 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 (recomendado); int8 (menor memoria, ligera perdida de calidad) |
| Idiomas soportados | turco (tr) |
| Licencia | Neo Axion OpenRAIL-M 1.0 (pesos); MIT (codigo) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es de diseno propio y combina varias etapas: un codificador de fonemas basado en ConvNeXt con capas de atencion de corta distancia, seguido de un modelado de prosodia a nivel de fonema mediante flow matching que muestrea duracion, tono (pitch) y energia. Despues, un decodificador mel tambien basado en ConvNeXt genera la representacion mel y un vocoder iSTFT de tipo Vocos produce la forma de onda final. La conversion de texto a fonemas es completamente basada en reglas (NeoNorm + NeoG2P), sin componente neuronal.

El modelo se entreno desde cero, sin pesos de terceros. Los textos de entrenamiento provienen del ISSAI Turkish Speech Corpus (CC BY 4.0) y de versiones filtradas de Ulas Polat y Kaan Aydinli (MIT), segun se detalla en el archivo ATIF.md. La model card indica que el checkpoint publicado corresponde al paso 56.000 de entrenamiento y a la etapa 1 del vocoder. No se especifica el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Sintesis de voz en turco a 24 kHz con una unica voz.
- Tres estilos de habla: normal, alegre (neseli) y energico (enerjik).
- Reproducibilidad mediante semilla (tohum): la misma semilla produce la misma voz.
- Pausas entre parrafos mediante lineas en blanco en el texto de entrada.
- Etiquetas de sonidos paralinguisticos entre corchetes: [gulme], [gulerek], [hmm], [ic cekme], [kahkaha], [kikirdama], [soru-hi], [sasirma-a], [sasirma-o], [sasirma-vay]. Estos son clips pregrabados del hablante original, no generados por el modelo.
- Lectura correcta de numeros, horas, fechas, monedas y abreviaturas en turco gracias a la normalizacion basada en reglas.
- Inferencia en CPU con aproximadamente 44 veces tiempo real usando dos hilos en fp32.
- No soporta tool calling, agentes, vision, audio de entrada ni capacidades multilingues.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones moviles: el modelo cabe en el almacenamiento de un telefono y se ejecuta en CPU, por lo que puede sintetizar avisos como horas de reunion o recordatorios sin conexion a red ni GPU.
- Sistemas de megafonia y anuncios en transporte publico: la lectura fiable de horas, numeros y abreviaturas (NeoNorm) permite generar anuncios de proxima parada o anden de forma automatica y con baja latencia.
- Asistentes de voz para personas con discapacidad visual en turco: al ser un modelo pequeno y rapido en CPU, puede integrarse en dispositivos de bajo coste para leer textos largos con pausas por parrafo.
- Prototipado rapido de interfaces de voz: los tres estilos y las etiquetas de sonidos permiten generar demos de UX conversacional sin infraestructura de GPU, usando la semilla para mantener consistencia entre iteraciones.
- Contenido educativo y audiolibros ligeros: la velocidad de 44x tiempo real en dos hilos de CPU permite procesar grandes volumenes de texto en servidores sin acelerador, con la salvedad de que la entonacion es mas plana en textos largos.
- Sistemas embebidos y domotica: el modelo puede ejecutarse en un unico nucleo de CPU, lo que lo hace apto para dispositivos del hogar que anuncian estados, temperaturas o eventos en turco.
- Generacion de avisos automatizados en aplicaciones de productividad: la lectura de fechas y monedas y el control de pausas facilitan la sintesis de resumenes de agenda o recordatorios financieros.

## Benchmarks y rendimiento

El autor publica mediciones sobre 48 frases de confirmacion no usadas en entrenamiento ni seleccion, evaluadas por la ruta de producto (front-end + modelo). Son metricas automaticas que no sustituyen una prueba de escucha.

| Modelo | UTMOS (mas alto mejor) | UTMOSv2 (mas alto mejor) | CER % (mas bajo mejor) | WER % (mas bajo mejor) | Entonacion (semitonos) | Velocidad (silabas/s) | Aspereza |
|---|---|---|---|---|---|---|---|
| Grabacion real (mismas frases) | 3,67 | 2,77 | 0,73 | 8,3 | 6,8 | 7,6 | 0,136 |
| Neo Axion 15 (~0,2B) | 3,79 | 2,75 | 0,89 | 8,3 | 7,6 | 7,5 | 0,135 |
| Neo Axion Nano | 3,69 | 2,74 | 0,62 | 8,1 | 5,2 | 7,7 | 0,138 |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta disenado para CPU. Con 5,1 millones de parametros, los pesos en fp32 ocupan aproximadamente 20 MB, por lo que la memoria necesaria es minima.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU. Cualquier GPU moderna podria ejecutarlo, pero el autor no publica requisitos ni rendimiento en GPU.
- Compatibilidad con GPU de consumo: si, el modelo es tan pequeno que cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: el paquete propio `neo_axion_nano` (Python, requiere torch, numpy, safetensors, huggingface_hub y pyloudnorm), con interfaz de linea de comandos (`python neo_axion_nano.py "Merhaba dunya" -o neo.wav -s enerjik`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 44 veces tiempo real con dos hilos de CPU en fp32, segun el autor. La version int8 reduce el uso de memoria a costa de una ligera perdida de calidad de audio.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con el modelo mayor de la misma familia. No se dispone de datos de otros modelos TTS turcos comparables en la informacion proporcionada.

| Modelo | Parametros | Idioma | Estilos | Licencia | Contexto/notas |
|---|---|---|---|---|---|
| Neo Axion Nano | 5,1 M | Turco | 3 | Neo Axion OpenRAIL-M 1.0 | Version temprana; entonacion mas plana |
| Neo Axion 15 | ~0,2 B | Turco | no disponible | no disponible | Mayor calidad de entonacion (7,6 semitonos frente a 5,2) |

## Limitaciones y advertencias

- Una sola voz y unicamente turco; no soporta otros idiomas ni cambio de hablante.
- La melodia (entonacion) es mas plana que la de Neo Axion 15; en textos largos el audio puede resultar algo monotonico. El autor reconoce que no supero su criterio interno de calidad en este aspecto (85 % del rango de la grabacion real).
- Los sonidos paralinguisticos entre corchetes son clips pregrabados, no generados por el modelo, por lo que su insercion depende de la disponibilidad de dichos clips.
- Puede haber errores de pronunciacion en nombres propios y palabras extranjeras.
- La version int8 reduce la memoria pero degrada ligeramente la calidad; se recomienda fp32.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero la sintesis puede producir pronunciaciones incorrectas en entradas no cubiertas por las reglas.
- La licencia OpenRAIL-M 1.0 permite uso comercial con atribucion obligatoria ("Neo Axion Nano — Northeasterly One") y prohibe la suplantacion de personas reales, el fraude, el engano y la publicacion ocultando que el audio es generado por IA (Apendice A de la licencia).
- Los audios generados son sinteticos y no deben presentarse como grabaciones de una persona real.
- Es una version temprana (paso 56.000, etapa 1 del vocoder); el autor anuncia mejoras en futuras versiones de Nano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northeasterlyone/neo-axion-nano
- Ejemplo de audio normal 1: https://huggingface.co/northeasterlyone/neo-axion-nano/resolve/main/ornekler/ornek_1_normal.wav
- Ejemplo de audio normal 2: https://huggingface.co/northeasterlyone/neo-axion-nano/resolve/main/ornekler/ornek_2_normal.wav
- Ejemplo de audio estilo alegre: https://huggingface.co/northeasterlyone/neo-axion-nano/resolve/main/ornekler/ornek_3_neseli.wav
- Ejemplo de audio estilo energetico: https://huggingface.co/northeasterlyone/neo-axion-nano/resolve/main/ornekler/ornek_4_enerjik.wav
