# zhagaramlabs/kuyil-5m

## Resumen

Kuyil 5M (குயில், "cuco" en tamil) es un modelo de síntesis de voz (text-to-speech) de tamano muy reducido especializado en tamil, desarrollado por Zhagaram Labs, un laboratorio sin animo de lucro centrado en IA para tamil. El modelo convierte texto en tamil, palabras inglesas en alfabeto latino y cifras (incluidas cantidades en rupias) en audio de 16 kHz, e incorpora el vocoder en el propio paquete: el recuento total es de 4.892.394 parametros, de los cuales 4.075.837 corresponden a los pesos en safetensors.

Su relevancia practica esta en la relacion calidad/tamano: sintetiza a un factor de tiempo real de 0,048 (entre 18 y 22 veces mas rapido que tiempo real) en un solo hilo de CPU, vocoder incluido, lo que lo hace apto para telefonos, lectores de pantalla y agentes de voz sin GPU. Segun la model card, en 168 frases estrictamente no vistas supera ligeramente la inteligibilidad de las grabaciones originales medidas con reconocimiento automatico (2,5 % de error de caracter frente a 2,7 %).

La arquitectura sigue la receta de PiVo-1.4M adaptada al tamil: codificador de texto y predictor de duracion, mas un decodificador causal que genera caracteristicas FARGAN cada 10 ms. Se distribuye con licencia CC BY 4.0 y solo dos voces (femenina y masculina) procedentes del corpus IndicTTS del IIT Madras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS tipo PiVo: codificador de texto + predictor de duracion + decodificador causal FARGAN, con vocoder FARGAN integrado |
| Parametros totales | 4.892.394 (con vocoder); 4.075.837 en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; max_token_frames = 200 en la configuracion de sintesis |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | tamil (ta), ingles (en, palabras en alfabeto latino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo de salida | 16 kHz |
| Voces | 2 (femenina, masculina) |
| Ancho / cabezas | width 192, ff_width 512, 4 cabezas, 2 cabezas KV |
| Capas | 8 de texto, 4 de decodificador |
| Vocabulario | 128 |
| Dataset de entrenamiento | SPRINGLab/IndicTTS_Tamil (IIT Madras) |

## Arquitectura y entrenamiento

El modelo reutiliza la receta de PiVo-1.4M reconstruida para tamil. La configuracion publicada es: vocabulario de 128, 2 voces, anchura 192, anchura de feed-forward 512, 4 cabezas de atencion con 2 cabezas KV, 8 capas de texto y 4 de decodificador, kernel 5, anchura de duracion 128, dimension de caracteristica 20, ventana 64, dropout 0,1 y max_token_frames 200. El decodificador causal predice 20 caracteristicas FARGAN cada 10 ms y el vocoder FARGAN de PiVo (incluido en `pivo/`) las convierte en audio.

Los datos proceden de IndicTTS Tamil del IIT Madras, via el espejo SPRINGLab/IndicTTS_Tamil: 9.437 frases de una hablante femenina y un hablante masculino. Tras recorte de bordes y division con deduplicacion de texto normalizado (0 % de solapamiento entre train, val y test), se empaquetan 8.876 enunciados (23,0 h): 8.559 de entrenamiento, 149 de validacion y 168 de test. El alineamiento fonetico se obtuvo con Montreal Forced Aligner 3.4.3, entrenado sobre un conjunto de fonemas tamil propio y solo con la particion de entrenamiento. El entrenamiento usa smooth-L1 sobre caracteristicas normalizadas mas 0,1 x error cuadratico sobre log-duraciones, lote de 8, tasa de aprendizaje 3e-4 y 90 epocas en una H100 (3 semillas en paralelo por tamano); los pesos publicados corresponden a la epoca 23, la de menor perdida de validacion (0,2018). No se aplico el refinamiento adversarial de PiVo.

El frontend de texto (`frontend.py`) convierte letras tamil en 74 fonemas, aplica la alofonia de oclusivas del tamil hablado y las consonantes geminadas; el ingles en alfabeto latino pasa por CMUdict mapeado a fonemas tamil, y los numeros se leen como los pronuncia la gente.

## Capacidades

- Sintesis de voz a partir de texto en escritura tamil, con salida de audio a 16 kHz.
- Pronunciacion de palabras inglesas en alfabeto latino mediante mapeo CMUdict a fonemas tamil.
- Lectura de numeros y cantidades en rupias (₹) con la forma habitual de pronunciarlas.
- Dos voces seleccionables: femenina y masculina.
- Modelado de duraciones y alofonia de oclusivas del tamil hablado, incluidas consonantes geminadas.
- Inferencia en CPU: factor de tiempo real de 0,048 (18-22x mas rapido que tiempo real) en un solo hilo de CPU Apple Silicon.
- Exportacion a ONNX ademas de safetensors.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectores de pantalla en tamil: el modelo sintetiza texto de forma continua en un solo hilo de CPU, lo que permite integrarlo en dispositivos de asistencia sin GPU y con latencia muy baja (RTF 0,048).
- Agentes de voz y asistentes telefonicos: al generar audio 18-22 veces mas rapido que tiempo real, puede producir respuestas habladas en flujos conversacionales con requisitos estrictos de latencia.
- Aplicaciones moviles offline: el reducido tamano (4,9 M de parametros con vocoder) y la exportacion ONNX permiten empaquetar el modelo dentro de apps Android o iOS sin depender de la nube.
- Accesibilidad y locucion de contenido: lectura de noticias, articulos o interfaces en tamil, con manejo de cifras y cantidades en rupias tal como se pronuncian.
- Sistemas de anuncios y avisos automatizados: generacion de avisos hablados en tamil para transporte publico, comercios o servicios publicos, donde prima el coste por inferencia y la velocidad.
- Prototipado e investigacion en TTS de bajos recursos: al ser un modelo diminuto con receta y codigo publicos, sirve como base para experimentar con otras lenguas o voces del mismo esquema PiVo.
- Dooblaje de contenido textual a audio en tamil para videos o presentaciones, con dos voces disponibles para alternar narradores.

## Benchmarks y rendimiento

Evaluacion sobre 168 frases de test estrictamente no vistas de IndicTTS (0 % de solapamiento de texto normalizado con entrenamiento, MFA entrenado solo con la particion de entrenamiento), transcritas con IndicConformer-600M y comparadas con las grabaciones originales:

| Audio | Error de caracter | Error de palabra |
|---|---|---|
| Grabaciones originales | 2,7 % | 17,2 % |
| Kuyil 5M (v1.1, run `5m-s44`) | 2,5 % | 16,0 % |

| Metrica de eficiencia | Valor |
|---|---|
| Factor de tiempo real (RTF) | 0,048 |
| Velocidad relativa | 18-22x tiempo real |
| Hardware de la medicion | 1 hilo de CPU Apple Silicon, vocoder incluido |

La model card indica que las tres tallas (1.4M, 5M, 20M) igualan o superan la inteligibilidad de las grabaciones originales. No se han publicado valoraciones de naturalidad por oyentes nativos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para CPU y su tamano (4,9 M de parametros) es compatible con cualquier equipo convencional.
- GPU recomendadas: no necesarias. El entrenamiento se realizo en una H100, pero la inferencia esta optimizada para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no es el escenario previsto.
- Despliegue: el repositorio oficial `github.com/zhagaramlabs/kuyil` con `uv sync` y `synth.py`; en Python, `synth.load("kuyil-5m")` y `speak(text, "female")` devuelve audio de 16 kHz como array de NumPy. Pesos tambien en ONNX.
- Latencia y throughput: RTF de 0,048 en un hilo de CPU Apple Silicon, es decir, aproximadamente 20 segundos de audio por segundo de computo (18-22x tiempo real).
- No se documentan requisitos de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kuyil 5M | 4,9 M (con vocoder) | ta, en (palabras) | 2 | CC BY 4.0 | TTS tamil ultraligero para CPU |
| Kuyil 1.4M | no disponible en la informacion | ta, en | no disponible | CC BY 4.0 | Variante mas pequena de la misma familia |
| Kuyil 20M | no disponible en la informacion | ta, en | no disponible | CC BY 4.0 | Variante mayor de la misma familia |
| PiVo-1.4M | 1,4 M | no disponible | no disponible | no disponible | Receta y vocoder FARGAN originales en los que se basa Kuyil |

No se dispone de datos de benchmarks de modelos TTS comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo dos voces, ambas procedentes de lectura de estudio de tamil literario; el habla conversacional sonara leida.
- Tanglish: el frontend de texto lo procesa, pero el modelo nunca ha escuchado habla tanglish, por lo que la pronunciacion puede no ser fiable.
- La naturalidad no ha sido evaluada por oyentes nativos; la metrica disponible es de inteligibilidad via reconocimiento automatico.
- Entrenado unicamente con IndicTTS Tamil (23,0 h, dos hablantes); la cobertura de estilos, edades y acentos es muy limitada.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del vocabulario tamil o en ingles no cubierto por CMUdict.
- Las voces corresponden a dos personas reales grabadas para la base de datos TTS del IIT Madras: no deben usarse para suplantar identidades y debe indicarse que el audio es sintetico cuando sea relevante.
- Licencia CC BY 4.0: el uso comercial esta permitido, pero exige atribucion a Zhagaram Labs y a IndicTTS del IIT Madras, y conservar los avisos del fichero `NOTICE`.
- No se documentan tecnicas de cuantizacion ni soporte de otros formatos de despliegue mas alla de safetensors y ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/kuyil-5m
- Codigo: https://github.com/zhagaramlabs/kuyil
- Web de Zhagaram Labs: https://zhagaramlabs.com
- Variante kuyil-1.4m: https://huggingface.co/zhagaramlabs/kuyil-1.4m
- Variante kuyil-20m: https://huggingface.co/zhagaramlabs/kuyil-20m
- Modelo base de la receta (PiVo-1.4M): https://huggingface.co/empero-ai/PiVo-1.4M
- Dataset: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Tamil
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Muestras de audio: https://huggingface.co/zhagaramlabs/kuyil-5m/resolve/main/samples/female.wav y https://huggingface.co/zhagaramlabs/kuyil-5m/resolve/main/samples/male.wav
