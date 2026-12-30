# NikitHamal/sakhiya-laya

## Resumen

Sakhiya Laya es un modelo de sintesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, distribuido en Hugging Face bajo el identificador `NikitHamal/sakhiya-laya`. Se trata de un sistema compacto de 4.551.184 parámetros (4,5 millones) que combina un codificador-decodificador neuronal con un sintetizador acústico ligero de tipo source-filter denominado LayaSF, lo que permite generar audio a 24 kHz en mono con un coste computacional muy reducido.

El modelo se publica en dos formatos cuantizados: ONNX en INT8 (5,10 MB repartidos entre el codificador de fonemas y prosodia, de 1,92 MB, y el decodificador de parámetros acústicos, de 3,17 MB) y un paquete GGUF nativo en Q8_0 de 4,72 MB. Segun la model card, alcanza un WER del 11,56 % y un CER del 2,73 % en un benchmark cerrado de 32 prompts en nepalí, con un factor de tiempo real de 0,025x en CPU mediante ONNX Runtime.

Su relevancia radica en que cubre un idioma poco representado en el ecosistema TTS (nepalí, `ne`) con un modelo de menos de 5 MB que puede ejecutarse en navegador mediante un SDK web o en servidor con ONNX Runtime, lo que facilita su integracion en aplicaciones de accesibilidad, lectura de contenido o interfaces conversacionales en entornos con recursos limitados. La licencia Sakhiya Preview Model License 2.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal acoplado a un sintetizador acustico source-filter (LayaSF) |
| Parametros totales | 4.551.184 (4,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v2.0 (solo uso no comercial) |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamano de pesos | 5,10 MB (ONNX INT8) / 4,72 MB (GGUF Q8_0) |
| Factor de tiempo real (CPU, ONNX) | 0,025x |
| WER / CER en bucle cerrado | 11,56 % / 2,73 % (benchmark de 32 prompts en nepalí) |
| Libreria | ONNX |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. Por un lado, un codificador-decodificador neuronal: el codificador de fonemas y prosodia (`laya_enc.int8.onnx`, 1,92 MB) transforma la secuencia de fonemas de entrada en representaciones intermedias, y el decodificador de parámetros acústicos (`laya_dec.int8.onnx`, 3,17 MB) genera los parámetros acústicos necesarios para la sintesis. Por otro lado, el sintetizador source-filter LayaSF, una implementacion ligera de procesado digital de senal que convierte esos parámetros acústicos en la forma de onda final a 24 kHz en mono. La configuracion de simbolos foneticos y los parametros DSP del sintetizador se almacenan en `config.json`.

No se dispone de informacion sobre el conjunto de entrenamiento (numero de tokens, horas de audio, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO), ya que la model card no la detalla. El autor publica la implementacion de referencia del sintetizador source-filter en JavaScript (`docs/laya_sf.js`) dentro del repositorio de GitHub del proyecto, lo que permite reproducir la sintesis fuera del entorno de inferencia neuronal. Tampoco se han publicado detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion especiales.

## Capacidades

- Sintesis de voz (text-to-speech) en nepalí a partir de texto fonetizado.
- Generacion de audio a 24 kHz en mono con un sintetizador source-filter de bajo coste.
- Ejecucion en navegador mediante el SDK web `sakhiya.js` (`Sakhiya.load` y `voice.play`).
- Ejecucion en servidor con ONNX Runtime usando los dos modulos ONNX y `config.json`.
- Ejecucion con el paquete GGUF cuantizado Q8_0 de 4,72 MB.
- Funcionamiento en CPU con un factor de tiempo real de 0,025x (aproximadamente 40 veces mas rapido que el tiempo real segun la model card).
- No soporta tool calling ni function calling (es un modelo TTS, no un modelo de lenguaje).
- No soporta agentes ni razonamiento multietapa.
- No soporta vision, audio de entrada ni otras modalidades fuera de la sintesis de habla.
- No se documentan capacidades multilingues fuera del nepalí.

## Casos de uso

- **Lectura de contenido en nepalí en el navegador**: integrar `sakhiya.js` en una web o aplicacion web para leer articulos, noticias o textos en nepalí mediante el SDK, sin servidor ni GPU, aprovechando los 5,10 MB del modelo ONNX y su ejecucion en CPU.
- **Accesibilidad para personas con discapacidad visual**: generar narraciones en nepalí en aplicaciones de lectura de pantalla o dispositivos con recursos muy limitados, donde el factor de tiempo real de 0,025x en CPU garantiza audio en tiempo real sin hardware especializado.
- **Asistentes de voz en nepalí para dispositivos embebidos**: desplegar los modulos ONNX o el GGUF en un dispositivo con CPU modesto para interfaces de voz (informacion de servicios publicos, menus telefonicos) gracias al tamano inferior a 5 MB.
- **Interfaces conversacionales de bajo coste**: combinar el modelo con un sistema de dialogo y ejecutar la sintesis en el propio servidor con ONNX Runtime, reduciendo el coste frente a modelos TTS de cientos de MB.
- **Generacion de audiolibros y material educativo**: sintetizar narraciones de textos en nepalí para contenidos educativos o de investigacion, dado el WER cerrado del 11,56 % y el CER del 2,73 % en el benchmark de 32 prompts.
- **Sistemas de informacion publica y avisos**: producir locuciones automaticas en nepalí para alertas o notificaciones, con comandos de sintesis sencillos sobre las entradas foneticas definidas en `config.json`.
- **Prototipado de SDK web y demos**: usar la demo publica y el SDK para validar integraciones antes de pasar a un motor TTS propio, aprovechando la referencia de sintetizador source-filter en JavaScript.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| WER en bucle cerrado | 11,56 % | Benchmark de 32 prompts en nepalí, 24 kHz mono |
| CER en bucle cerrado | 2,73 % | Benchmark de 32 prompts en nepalí, 24 kHz mono |
| Factor de tiempo real (RTF) | 0,025x | Inferencia ONNX en CPU |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica practicamente; con 5,10 MB de pesos en ONNX INT8 o 4,72 MB en GGUF Q8_0, el modelo cabe en cualquier dispositivo, incluido CPU sin GPU.
- **GPU recomendadas**: no se especifican; la model card valida el funcionamiento en CPU con ONNX Runtime. Cualquier GPU moderna es mas que suficiente pero no resulta necesaria.
- **Consumer GPU**: si, cabe trivialmente en cualquier GPU de consumo; tambien en CPU y, segun el SDK web, en el navegador.
- **Opciones de despliegue**: ONNX Runtime (servidor), SDK web `sakhiya.js` (navegador) y el paquete GGUF Q8_0 (integracion con runtimes GGUF; el modelo no documenta compatibilidad con llama.cpp ni Ollama de forma explicita).
- **Latencia y throughput**: factor de tiempo real de 0,025x en CPU con ONNX, es decir, aproximadamente 40 veces mas rapido que el tiempo real. El throughput exacto no esta disponible.
- **Sintetizador DSP**: requiere implementar o integrar el sintetizador source-filter LayaSF (referencia en `docs/laya_sf.js` o equivalente nativo) junto a los dos modulos ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Laya | 4,5M | No disponible | Nepalí (`ne`) | Sakhiya Preview Model License 2.0 (no comercial) | ONNX INT8, GGUF Q8_0 |
| Alternativas TTS para nepalí | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos TTS open source multilingues (p. ej. XTTS, Piper) | No disponibles en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se proporcionan datos de modelos comparables en la informacion disponible. Sakhiya Laya destaca especialmente por su tamano extremadamente reducido (menos de 5 MB cuantizado) y por estar orientado exclusivamente al nepalí.

## Limitaciones y advertencias

- **Licencia no comercial**: la Sakhiya Preview Model License v2.0 permite solo uso personal, educativo y de investigacion, con atribucion obligatoria ("Voice by Sakhiya" y enlace al repositorio); prohibe el uso comercial, la redistribucion de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o los pesos, y la suplantacion de identidad.
- **Un solo idioma**: solo nepalí (`ne`); no hay soporte multilingue documentado.
- **Alcance del benchmark**: los resultados de WER (11,56 %) y CER (2,73 %) provienen de un benchmark pequeno de 32 prompts en nepalí, con evaluacion en bucle cerrado, lo que limita la generalizacion de las cifras.
- **Riesgo de alucinacion**: no se documenta, pero al ser un modelo TTS puede presentar errores de pronunciacion, prosodia o fonetizacion en texto fuera de dominio; la entrada requiere fonemas segun la tabla de simbolos de `config.json`.
- **Restricciones de produccion**: la licencia no comercial impide su uso en productos comerciales; cualquier despliegue en produccion deberia revisar `LICENSE-MODELS.md` con detalle.
- **Dependencia del sintetizador DSP**: la inferencia no es solo neuronal; necesita el sintetizador source-filter LayaSF y los parametros DSP de `config.json`, por lo que una integracion incompleta puede degradar la calidad del audio.
- **Informacion de entrenamiento ausente**: no se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones subjetivas de calidad (MOS), lo que dificulta valorar la robustez en dominios distintos al evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya
- Repositorio en GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia del modelo: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
