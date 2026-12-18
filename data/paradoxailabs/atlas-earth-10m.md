# PARADOXAIlabs/atlas-earth-10m

## Resumen

Atlas-Earth-10M es un modelo de series temporales de 9.889.808 parametros desarrollado por ParadoxAI Lab (Aditya Kumar y Anupam Singh) que pronostica de forma conjunta siete elementos del sistema Tierra en estaciones de observacion: meteorologia, calidad del aire, oleaje y temperatura superficial del mar, nivel del mar, radiacion solar, suelo, caudales fluviales e indices climaticos lentos. Se entrena desde cero y no consume como entrada ningun pronostico de modelos numericos de prediccion (NWP), lo que lo convierte en un modelo autonomo de tipo world model.

Su relevancia actual radica en la metodologia: todas las reglas (datos, particiones, tamano del modelo, oponentes, estadistica y diez predicciones con probabilidades) se fijaron en un documento de pre-registro antes de descargar datos, y el conjunto de test de 2025 se evaluo una sola vez. El resultado publicado es de 155 victorias, 33 empates y 48 derrotas sobre 236 comparaciones frente a ECMWF IFS, NOAA GFS, ECMWF AIFS, CAMS, GFS-Wave, ECMWF WAM, persistencia y climatologia, con criterios de significacion estadistica explicitos (Diebold-Mariano con ajuste de Holm y bootstrap por bloques de estacion).

El modelo tiene un sucesor hibrido, Atlas-Earth-10M-H (9,94 millones de parametros), que anade guia de NWP y obtiene 160 victorias, 16 empates y 24 derrotas en 2026, aunque el v1 sigue siendo mejor en meteorologia de India.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de series temporales entrenado desde cero; no se detalla si es transformer, SSM u otra) |
| Parametros totales | 9.889.808 (9,89 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana temporal de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint PyTorch `.pt` (`earth10m_best.pt`, con pesos, config y scalers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de bloque, mecanismo de atencion o estado recurrente, ni diseno de la cabeza de prediccion). Lo que si se documenta es el regimen de entrenamiento: modelo de 9.889.808 parametros entrenado desde cero, con seleccion de checkpoint en validacion de 2024 (step 116.000) y evaluacion unica sobre 2025. El entrenamiento es conjunto (joint training) para los siete elementos del sistema Tierra, y se reporta que esta aproximacion conjunta queda un 3,19 % por debajo de una ejecucion solo meteorologica en validacion de 2024 (0,25876 frente a 0,25077), lo que supone el fallo estrecho de la prediccion E-10.

La innovacion metodologica principal es la disciplina de pre-registro: las reglas de evaluacion, los oponentes y las diez predicciones con probabilidad se commitearon en `atlas/PREREG_EARTH.md` antes de descargar datos. La evaluacion usa error absoluto medio por pares sobre horas-estacion comunes, con test de Diebold-Mariano (varianza Newey-West), ajuste de Holm a p < 0,01 e intervalo bootstrap al 95 % por bloques de estacion; solo si ambas condiciones se cumplen se declara victoria. No se menciona RLHF, DPO ni datos de instruccion, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Pronostico meteorologico a dia 1 de temperatura, temperatura de rocio, velocidad y direccion del viento y presion a nivel del mar en 8.791 estaciones.
- Pronostico de calidad del aire a dia 1 para PM2.5, NO2 y O3 en 1.281 monitores (481 en India).
- Pronostico oceanico de altura y periodo de ola y temperatura superficial del mar en boyas NDBC.
- Pronostico de nivel del mar en mareografos UHSLC, frente a marea armonica y persistencia de marea mas sobreelevacion.
- Pronostico de radiacion solar (media de 3 horas) y variables de suelo en estaciones USCRN.
- Pronostico de caudales fluviales en 8.478 aforos USGS.
- Pronostico de siete indices climaticos lentos (incluido Nino 3.4 y CO2).
- Funcionamiento autonomo sin entrada de NWP ni de otros pronosticos.
- Evaluacion estadistica formal con victorias, empates y derrotas por elemento.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingue, por no ser un modelo de lenguaje.

## Casos de uso

- Calidad del aire en India: el modelo gana a CAMS crudo y corregido por sesgo, persistencia y climatologia en PM2.5, NO2 y O3 de dia siguiente en unos 470 monitores, pese a haber visto casi ningun dato indio anterior a 2025. Es util como capa de prediccion local donde la cobertura de CAMS es debil.
- Relleno de huecos en redes de observacion: al pronosticar variables en estaciones concretas, puede usarse para generar valores esperados en sensores temporalmente caidos y detectar anomalias por desviacion respecto a la prediccion.
- Gestion de recursos hidricos: con 4 victorias y ninguna derrota frente a persistencia y climatologia en 8.478 aforos USGS, sirve como linea base operativa para alertas tempranas de crecida en cuencas con historico.
- Monitorizacion costera y portuaria: el pronostico de nivel del mar gana a marea armonica y a marea mas sobreelevacion fuera de India (19 victorias, 0 derrotas), lo que lo hace apto para avisos de marea meteorologica en mareografos UHSLC.
- Agricultura y gestion de suelo: 32 victorias y 0 derrotas frente a GFS soil (crudo y corregido), persistencia y climatologia en estaciones USCRN, util para planificacion de riego y siembra a partir de humedad y temperatura de suelo.
- Investigacion climatica y benchmarking: su pre-registro y su evaluacion unica lo convierten en una referencia reproducible para comparar modelos de sistema Tierra; el codigo y las reglas estan en el repositorio de GitHub.
- Analisis de indices climaticos lentos: con 15 victorias, 14 empates y 7 derrotas frente a persistencia amortiguada, persistencia y climatologia, puede emplearse como senal indicativa en estudios de ENSO y CO2, con cautela por ser una sola serie por indice.

## Benchmarks y rendimiento

Resultados del test de 2025 (puntuacion unica, 236 comparaciones): 155 WIN, 33 TIE, 48 LOSS.

| Elemento | WIN | TIE | LOSS | Oponentes |
|---|---:|---:|---:|---|
| Meteorologia (T, Td, WS, WD, SLP; dia 1; 8.791 estaciones) | 38 | 11 | 31 | ECMWF IFS, NOAA GFS, ECMWF AIFS (crudo y corregido por sesgo), persistencia, climatologia |
| Calidad del aire (PM2.5, NO2, O3; 1.281 monitores, 481 en India) | 28 | 2 | 0 | CAMS dia 1 (crudo, corregido; India), persistencia, climatologia |
| Oceano (altura y periodo de ola, SST; boyas NDBC) | 15 | 1 | 8 | GFS-Wave, ECMWF WAM (crudo, corregido), persistencia, climatologia |
| Nivel del mar (mareografos UHSLC) | 19 | 5 | 0 | marea armonica, marea + persistencia de sobreelevacion (crudo, corregido), persistencia, climatologia |
| Radiacion solar (USCRN, media de 3 h) | 4 | 0 | 2 | GFS DSWRF (crudo, corregido), persistencia |
| Suelo (USCRN) | 32 | 0 | 0 | GFS soil (crudo, corregido), persistencia, climatologia |
| Rios (8.478 aforos USGS) | 4 | 0 | 0 | persistencia, climatologia |
| Indices climaticos lentos (indicativo: una serie cada uno) | 15 | 14 | 7 | persistencia amortiguada, persistencia, climatologia |

Resultados de 2026 (enero-noviembre, mismo checkpoint sin cambios, 200 comparaciones): 138 WIN, 21 TIE, 41 LOSS. El sucesor Atlas-Earth-10M-H obtiene 160 WIN, 16 TIE y 24 LOSS en los mismos datos, y gana al v1 en 41 de 44 comparaciones compartidas.

Predicciones pre-registradas y su resultado:

| ID | Prediccion | P | Resultado |
|---|---|---|---|
| E-1 | India dia 1 T: WIN frente a IFS, GFS y AIFS crudos | 0,80 | cumplida |
| E-2 | Peor que Atlas-WX Stage 2 en India dia 1 T | 0,85 | cumplida, solo indicativa |
| E-3 | India dia 1 PM2.5: WIN frente a CAMS crudo | 0,80 | cumplida |
| E-4 | India dia 1 PM2.5: WIN frente a CAMS corregido por sesgo | 0,50 | cumplida |
| E-5 | Altura de ola dia 1: WIN frente a GFS-Wave crudo | 0,35 | fallida |
| E-6 | Nivel del mar dia 1: WIN frente a marea + persistencia de sobreelevacion | 0,45 | cumplida fuera de India; empate en India |
| E-7 | Rios: WIN frente al National Water Model | 0,30 | no probada |
| E-8 | Radiacion solar dia 1: WIN frente a GFS crudo | 0,55 | cumplida |
| E-9 | Nino 3.4 meses 1-3: empate o derrota frente a persistencia amortiguada | 0,70 | cumplida |
| E-10 | Entrenamiento conjunto dentro del 3 % de una ejecucion solo meteorologica | 0,50 | fallida por poco (3,19 % peor en validacion 2024) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,89 millones de parametros en precision completa (float32) el peso ronda los 40 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) es sobrada, y tambien es viable en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: el repositorio entrega el checkpoint PyTorch `earth10m_best.pt` con pesos, config y scalers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas-Earth-10M | 9,89 M | no disponible | 155 WIN / 33 TIE / 48 LOSS (2025); 138 / 21 / 41 (2026) | Apache 2.0 | Hugging Face (PARADOXAIlabs) |
| Atlas-Earth-10M-H | 9,94 M | no disponible | 160 WIN / 16 TIE / 24 LOSS (2026); mejor que v1 en 41 de 44 comparaciones | Apache 2.0 | Hugging Face (PARADOXAIlabs) |
| Atlas-WX Stage 2 | no disponible | no disponible | Mejor que Atlas-Earth-10M en India dia 1 T (indicativo) | no disponible | Repositorio del laboratorio |
| ECMWF IFS, NOAA GFS, ECMWF AIFS | no disponible (modelos NWP) | no disponible | Atlas-Earth-10M pierde frente a IFS, GFS y AIFS corregidos en temperatura y punto de rocio dia 1, y frente a todos los NWP en presion y direccion de viento fuera de India | no disponible | Servicios operativos |
| Google DeepMind FGN2 (WeatherNext 2), NVIDIA FourCastNet v2, Microsoft Aurora 1.0 | no disponible | no disponible | No comparados en la evaluacion | no disponible | No disponible en esta ficha |

## Limitaciones y advertencias

- Derrota frente a NWP en meteorologia: pierde frente a IFS, GFS y AIFS corregidos por sesgo en temperatura y punto de rocio de dia 1, y frente a todos los sistemas NWP en presion a nivel del mar y direccion del viento fuera de India. En India gana a IFS, GFS y AIFS crudos en temperatura, pero pierde frente a IFS y AIFS corregidos.
- Derrota en oleaje: pierde frente a GFS-Wave y ECMWF WAM en altura de ola, y la prediccion E-5 (victoria frente a GFS-Wave crudo) fallo.
- Derrota en radiacion solar: pierde frente a GFS corregido por sesgo, aunque gana al GFS crudo.
- Indices climaticos lentos: CO2 y cobertura de nieve en el hemisferio norte pierden frente a persistencia amortiguada; ademas, la evaluacion es indicativa con una sola serie por indice.
- Entrenamiento conjunto penalizado: el modelo multi-elemento queda un 3,19 % por debajo de una ejecucion solo meteorologica en validacion de 2024.
- Cobertura geografica desigual: el archivo de entrenamiento contiene casi ningun dato de calidad del aire de India anterior a 2025, por lo que el buen resultado en India es practicamente zero-shot y debe tratarse con cautela.
- Comparaciones no realizadas: no se ha probado frente a Atlas-WX Stage 2 en condiciones equivalentes, ni frente a FGN2, FourCastNet v2, Aurora 1.0, NOAA STOFS, National Water Model, GloFAS ni la pluma ENSO del IRI. El autor no reclama ser el mejor del mundo.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.
- Repositorio sin descargas ni likes en el momento de la consulta y tamano de repo de 0,0 GB, lo que sugiere que los archivos pueden no estar subidos o que la ficha es muy reciente; conviene verificar la disponibilidad real del checkpoint antes de integrarlo en produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues, por lo que no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m
- Sucesor hibrido: https://huggingface.co/PARADOXAIlabs/atlas-earth-10m-h
- Todos los modelos del laboratorio: https://huggingface.co/PARADOXAIlabs
- Codigo y reglas (carpeta `atlas/earth/`): https://github.com/paradoxailab/paradox-world-model
- Pre-registro: https://github.com/paradoxailab/paradox-world-model/blob/main/atlas/PREREG_EARTH.md
- Web del laboratorio: https://paradoxailab.com
- Aplicacion AtlasWeb: https://atlaswebapp.paradoxailab.com
- Substack: https://paradoxailab.substack.com
- YouTube: https://www.youtube.com/@paradoxailab
- Instagram: https://www.instagram.com/paradoxailab/
- X: https://x.com/paradoxailab
- LinkedIn: https://www.linkedin.com/company/paradoxai-lab/
- LinkedIn de Aditya Kumar: https://www.linkedin.com/in/aditya-kumar16/
- LinkedIn de Anupam Singh: https://www.linkedin.com/in/anupam16singh/
- Contacto: info@paradoxailab.com
