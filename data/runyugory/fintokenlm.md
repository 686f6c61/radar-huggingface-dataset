# RunyuGORY/FinTokenLM

## Resumen

FinTokenLM es un proyecto de investigacion academica desarrollado por Runyu Gao (Universidad de Pekin) que propone un enfoque de tokenizacion por comportamiento para series temporales financieras. En lugar de tratar los precios como valores continuos, el modelo codifica la microestructura de mercado en tokens discretos de 19 bits (intensidad de volatilidad, ritmo de operaciones, direccion y un token conductual aprendido de 32 clases) generados cada 5 minutos a partir de datos de los ultimos 60 minutos.

Sobre esa representacion tokenizada se entrena un transformer decoder-only muy pequeno (2 capas, anchura 64, 4 cabezas) que lee 288 grupos historicos (24 horas) y muestrea de forma autorregresiva 384 trayectorias futuras de escenarios, ademas de una cabeza directa de excedencia de volatilidad realizada a 1 hora. El autor reporta mejoras de Brier score frente a baselines manuales y arquitecturas GRU en mas de 1,02 millones de horas-mercado evaluadas.

Su relevancia practica no reside en el tamano del modelo (13,7 MB de checkpoints), sino en la idea de vocabulario financiero discreto y en el coste de inferencia: codificacion en 489 microsegundos de mediana, payload de 748 bytes por archivo `.qlm` y cero coste de API de LLM. Es un artefacto de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (2 capas, d=64, 4 cabezas) + tokenizador financiero de 32 clases |
| Parametros totales | No disponible de forma explicita; checkpoints de ~13,7 MB en 27 ficheros (9 configuraciones de entrada x 3 semillas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 288 grupos historicos (24 horas en rejilla de 5 minutos); salida de 384 trayectorias de 13 x 5 min |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` sin cuantizacion publicada) |
| Idiomas soportados | zh, en (documentacion y etiquetas; la entrada es numerica) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints), `.npz` (lexicon, diccionario, baselines), `.qlm` (archivo de 748 bytes para inferencia) |

## Arquitectura y entrenamiento

La arquitectura tiene dos componentes. El primero es el **Financial Tokenizer** (`weights/lexicon.npz`, 122 KB), que codifica 64 caracteristicas de microestructura sobre ventanas de 5, 15, 30 y 60 minutos en una rejilla de 15 segundos y emite un token discreto de 19 bits cada 5 minutos: `I` (6 bits, intensidad de volatilidad en 48 bins), `P` (4 bits, ritmo de conteo de operaciones en 16 bins), `D` (4 bits, movimiento direccional con flag de salto, 14 clases) y `W` (5 bits, token conductual de 32 clusters supervisado por 66 indicadores de riesgo futuro multi-horizonte). La inferencia usa estrictamente operaciones cerradas pasadas, lo que evita fuga de informacion.

El segundo es el **modelo de lenguaje financiero**: un transformer decoder-only de 2 capas, anchura 64 y 4 cabezas que procesa 288 grupos historicos y muestrea autorregresivamente 384 trayectorias de escenario (13 pasos de 5 minutos, con los primeros 5 minutos reservados como buffer de ejecucion), junto a una cabeza de excedencia de volatilidad realizada a 1 hora. Se publican 27 checkpoints que cubren 9 configuraciones de entrada (`word`, `base`, `candle`, `raw`, `raw_word`, `shape`, `soft`, `raw_shape`, `raw_soft`) x 3 semillas (47, 131, 509). Los datos provienen de archivos historicos publicos de Binance spot, con transferencia zero-shot evaluada en Bybit. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de series temporales financieras: muestreo autorregresivo de 384 trayectorias de escenario a 13 pasos de 5 minutos.
- Estimacion de excedencia de volatilidad realizada a 1 hora mediante cabeza dedicada.
- Tokenizacion conductual de microestructura de mercado en un vocabulario discreto de 32 clases.
- Transferencia zero-shot entre exchanges (entrenado con Binance spot, evaluado en Bybit, 11 mercados).
- Compresion extrema de contexto: 24 horas de historial en un fichero `.qlm` de 748 bytes.
- Inferencia en CPU local con coste cero de API de LLM (mediana de 489 microsegundos por codificacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica a la entrada numerica; la documentacion esta en chino e ingles.
- Modo de razonamiento explicito (etiquetas think), vision o audio: no disponible.

## Casos de uso

- **Investigacion academica en tokenizacion financiera**: el modelo y su lexico permiten reproducir los experimentos de ablacion (token conductual `W` frente a categorizacion manual `C`) sobre datos publicos de Binance, con scripts de verificacion offline incluidos en el repositorio.
- **Generacion de escenarios para pruebas de estres**: las 384 trayectorias muestreadas a 13 pasos de 5 minutos sirven para alimentar simulaciones de riesgo y comprobar el comportamiento de una estrategia bajo escenarios plausibles, no solo bajo el camino historico.
- **Experimentacion con senales de riesgo a corto plazo**: la cabeza de excedencia de volatilidad a 1 hora ofrece una salida binaria/probabilistica usable como filtro en estudios de timing o de gestion de exposicion, siempre en entorno de investigacion.
- **Prototipado de pipelines de datos de microestructura**: el codificador convierte 64 caracteristicas de ventanas de 5 a 60 minutos en tokens de 19 bits en 489 microsegundos, lo que permite materializar series tokenizadas a gran escala en CPU sin coste de API.
- **Auditoria y replicacion de resultados**: el repositorio incluye una suite de verificacion offline (`experiments/meaning/transfer/receive.py` sobre 84.796 horas-mercado) que permite comprobar las cifras publicadas de Brier score sin infraestructura de GPU.
- **Formacion y docencia en sistemas cuantitativos**: el proyecto nace como trabajo final de un curso de trading cuantitativo y ofrece un caso completo y autocontenido (tokenizador, modelo, baselines estadisticos `har.json`, `candle.json`, `trade.json` y consola interactiva `app.py`).

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado (Brier score, menor es mejor) |
|---|---|---|
| Tokenizador (`W` frente a `C` manual) | 31 mercados no vistos, rolling mensual (235.039 horas-mercado) | -2,02 % / -2,64 % Brier (31/31 mercados ganados) |
| Tokenizador (version congelada de julio) | 29 mercados no vistos, 4 meses out-of-time (84.796 horas-mercado) | -1,09 % [0,85; 1,34] frente a `C`; -0,41 % adicional con `V` revisado |
| Ablacion bare-ID (sin centroides ni cabeza auxiliar) | 29 mercados nuevos (84.796 horas-mercado) | -3,62 % [2,93; 4,29] al anadir `W` de 5 bits (25/29 mercados mejorados) |
| LM de secuencia frente a sin palabra / K-line de 1 minuto | 3 cohortes no vistas (618.495 horas-mercado) | +3,19 % / +1,59 % / +3,07 % frente a sin palabra; +5,81 % / +2,50 % / +1,97 % frente a K-line de 1 minuto |
| Fusion a nivel de probabilidad | Stack fuerte de 5 modelos + regresion logistica sobre ultimo token | -0,492 % [0,232; 0,758] sobre el stack fuerte (22/29 mejorados) |
| Duracion de excedencia (trayectorias AR) | 3 cohortes, decoder GRU emparejado | -10,69 % / -11,19 % / -9,82 % en RPS de duracion |
| Cross-exchange y computo | 11 mercados de Bybit + lote CPU local (16 mercados) | Transferencia zero-shot de ventana larga; 489 microsegundos de mediana por codificacion; payload de 10 B; coste 0 USD de API |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial; los 27 checkpoints ocupan ~13,7 MB en total, por lo que un unico checkpoint de 2 capas y d=64 es del orden de cientos de KB y cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: no requiere GPU; la inferencia de referencia se ejecuta en CPU local (lote CPU batch de 16 mercados segun el autor).
- **Consumer GPU**: si, cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- **Opciones de despliegue**: scripts PyTorch del repositorio `gry1024/FinTokenLM`; demo offline en HTML/JS (`FinTokenLM.zip`, 4,1 MB, abrible en Chrome/Edge); consola interactiva `app.py`. No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 489 microsegundos de mediana por codificacion (medida declarada por el autor); throughput sostenido no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinTokenLM | Transformer decoder-only sobre tokens conductuales de microestructura | ~13,7 MB de checkpoints (27 ficheros) | 288 grupos (24 h) | MIT | Hugging Face + GitHub |
| Baselines estadisticos del propio proyecto (`har`, `candle`, `trade`) | Modelos estadisticos de volatilidad | No disponible | No disponible | MIT (mismo repo) | Incluidos en `models/*.json` |
| Decoder GRU emparejado (comparativa del autor) | RNN sobre la misma representacion | No disponible | No disponible | No disponible | Solo como referencia en el repo |

No se han identificado en la informacion disponible otros modelos comparables de tokenizacion conductual financiera con licencia abierta; la comparativa con alternativas comerciales de predicion de series temporales no esta disponible.

## Limitaciones y advertencias

- **Alcance estrictamente de investigacion**: el propio autor declara que el material se publica solo para investigacion cuantitativa y reproducibilidad educativa; no hay evidencia de validacion en produccion ni de permisos explicitos para uso comercial mas alla de la licencia MIT.
- **Riesgo de alucinacion y sobreajuste**: es un modelo generativo de trayectorias; las 384 rutas muestreadas no son predicciones puntuales y pueden converger a patrones aprendidos del dataset de Binance.
- **Dominio limitado**: entrenado con datos de Binance spot y evaluado en Bybit; su comportamiento fuera de criptomercados o en regimenes de mercado no representados es desconocido.
- **Ventana temporal corta**: contexto de 24 horas y horizonte de 13 pasos de 5 minutos; no es adecuado para predicciones de medio o largo plazo.
- **Cero traccion publica**: 0 descargas y 0 likes en Hugging Face en la fecha de creacion del registro; no existe comunidad ni soporte que valide los resultados de forma independiente.
- **Falta de documentacion de entrenamiento**: no se especifican tokens de entrenamiento, composicion del dataset, regimen de RLHF/DPO ni semillas de preprocesado completas.
- **Dependencia de datos de mercado en tiempo real**: la consola `app.py` consume datos publicos de mercado en modo solo lectura; cualquier uso en decision real de trading requiere validacion propia y cumplimiento normativo.
- **Sesgos**: no se documentan analisis de sesgo; al entrenar con datos de un exchange y un periodo concreto, puede heredar sesgos de liquidez y de regimen de volatilidad de ese periodo.

## Enlaces

- Hugging Face: https://huggingface.co/RunyuGORY/FinTokenLM
- Repositorio GitHub (codigo, consola interactiva y suite de verificacion offline): https://github.com/gry1024/FinTokenLM
- Paquete de demo offline (4,1 MB): https://github.com/gry1024/FinTokenLM/raw/main/demo/FinTokenLM.zip
