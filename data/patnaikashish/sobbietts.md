# PatnaikAshish/SobbieTTS

## Resumen

SobbieTTS es un modelo de sintesis de voz (text-to-speech) en ingles de tamano muy reducido, aproximadamente 4,5 millones de parametros incluyendo el generador de forma de onda, desarrollado por PatnaikAshish como un fine-tune experimental sobre la arquitectura `tiny-voca` de Muhammed Nazeem. Su proposito es ofrecer sintesis de voz expresiva que funcione integramente en CPU y de forma offline mediante ONNX Runtime, sin necesidad de GPU ni de servicios en la nube.

El modelo genera audio WAV mono a 24 kHz y ofrece dos voces predefinidas: `F` (femenina, la principal y mas expresiva) y `M` (masculina). El repositorio incluye los pesos en formato ONNX (unos 21 MB) y PyTorch (unos 18 MB), ademas de un fonemizador offline (`dizione`) con lexico de pronunciacion ingles y una demo web autocontenida que corre en el navegador con ONNX Runtime Web y Pyodide.

Es relevante para escenarios de despliegue en dispositivos con recursos limitados (edge computing, aplicaciones de escritorio, sistemas embebidos o entornos sin conectividad) donde un TTS basado en servicios cloud no es viable. No obstante, se trata de un proyecto de caracter lúdico y experimental, con solo dos voces y soporte exclusivo de ingles, por lo que no compite en calidad ni cobertura con sistemas TTS de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `tiny-voca` (TTS neural con generador de forma de onda incluido); detalles internos no disponibles |
| Parametros totales | ~4,5 M (incluye generador de forma de onda) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportacion ONNX lista para CPU; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`) y PyTorch (`sobbie.pt`) |

## Arquitectura y entrenamiento

La informacion disponible indica que SobbieTTS parte de la arquitectura `tiny-voca` y que fue afinado sobre un conjunto de datos de habla expresiva en ingles. No se detalla la composicion interna de la red (codificador de texto, predictor acustico, generador de forma de onda), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo incluye en su grafo el generador de forma de onda, de ahi que los 4,5 millones de parametros abarquen el pipeline completo de sintesis.

La innovacion practica principal es la exportacion a ONNX Runtime con ejecucion en CPU y la integracion de un fonemizador offline (`dizione`) que evita dependencias de red. El pipeline de entrada acepta tokens foneticos, marcas de acento (`stress`), identificador de voz (`voice`: 0 = F, 1 = M) y parametros de control de prosodia (`speed`, `pitch_shift`, `pitch_range`), lo que permite ajustar velocidad y expresividad en tiempo de inferencia.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida WAV mono a 24 kHz.
- Dos voces seleccionables: `F` (femenina expresiva, principal) y `M` (masculina).
- Control de prosodia en inferencia: velocidad (`--speed`), rango de tono (`--pitch-range`, por defecto 1,15) y desplazamiento de tono (`--pitch-shift`, donde 0,058 equivale aproximadamente a un semitono).
- Fonemizacion offline mediante `dizione` con lexico de pronunciacion ingles incluido en el repositorio.
- Ejecucion en CPU con ONNX Runtime, configurable en numero de hilos (`--threads`, por defecto 4).
- Procesamiento de textos de varias frases con division automatica por signos de puntuacion (via `speak.py`).
- Demo web autocontenida en el navegador (ONNX Runtime Web + Pyodide).
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Lectura por voz en aplicaciones de escritorio offline: integracion del grafo ONNX en una app local para narrar textos sin conexion, aprovechando que el modelo pesa unos 21 MB y no requiere GPU.
- Sistemas embebidos y edge computing: despliegue en dispositivos con CPU limitada (Raspberry Pi, mini-PC, terminales industriales) donde un TTS cloud no es viable por latencia o falta de red.
- Accesibilidad en interfaces: sintesis de avisos, mensajes de estado o contenido de pantalla para usuarios con discapacidad visual en entornos de escritorio o kiosco.
- Prototipado rapido de asistentes conversacionales: generacion de respuestas habladas en demos y pruebas de concepto donde el coste de infraestructura debe ser minimo.
- Juguetes, dispositivos interactivos y proyectos de aficionado: el tamano reducido y la licencia Apache-2.0 permiten incorporarlo a hardware de bajo coste con dos voces diferenciadas.
- Pruebas de integracion en navegador: uso de la demo web (ONNX Runtime Web + Pyodide) para validar pipelines TTS sin backend ni instalacion de dependencias nativas.
- Generacion de audio para contenido corto: locuciones de frases, avisos o mensajes breves con control de velocidad y tono mediante los parametros de prosodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, RTF) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no requeridas. El modelo no documenta ruta GPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto; funciona en CPU de proposito general.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider) como via principal; script CLI `speak.py`; demo web con ONNX Runtime Web y Pyodide; pesos PyTorch (`sobbie.pt`) para inferencia en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS de este tipo).
- Latencia y throughput estimados: no disponibles. La model card solo indica que "funciona rapido en CPU" sin cifras; el numero de hilos es configurable (`--threads`, por defecto 4).
- Huella en disco: ~21 MB (`onnx/model.onnx`) o ~18 MB (`sobbie.pt`), mas el lexico del fonemizador y dependencias Python.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Voces | Hardware | Licencia | Contexto/formato |
|---|---|---|---|---|---|---|
| SobbieTTS | ~4,5 M | Ingles | 2 (F, M) | CPU (ONNX) | Apache-2.0 | ONNX, PyTorch |
| tiny-voca (modelo base) | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |
| Piper TTS | No disponible en la informacion proporcionada | Multiples | Multiples | CPU | No disponible en la informacion proporcionada | ONNX |
| Coqui TTS (familia) | Variable segun modelo | Multiples | Multiples | CPU/GPU | No disponible en la informacion proporcionada | PyTorch |

La informacion proporcionada solo permite confirmar la relacion directa con `tiny-voca` como modelo base. No se dispone de datos verificados de parametros, contexto ni rendimiento de las alternativas citadas, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay cobertura multilingue.
- Solo dos voces (`F` y `M`); no se documenta clonacion de voz ni voces adicionales.
- Proyecto experimental y de caracter lúdico segun el autor ("fine-tuned... just for fun"); no esta pensado como solucion de produccion de alta calidad.
- La pronunciacion de nombres extranjeros, acronimos raros y grafias complejas depende del fonemizador `dizione` y puede ser incorrecta.
- Textos muy largos deben dividirse por signos de puntuacion; `speak.py` lo hace automaticamente, pero otras integraciones deben gestionarlo.
- No se documentan sesgos especificos del dataset de entrenamiento ni tasas de alucinacion o artefactos de audio; al ser un fine-tune sobre habla expresiva, la prosodia puede resultar exagerada en contextos formales.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar la calidad del audio en el dominio de aplicacion antes de desplegarlo.
- Sin benchmarks publicados: no es posible comparar objetivamente su calidad (MOS, inteligibilidad) con alternativas.
- El repositorio figura con 0,0 GB de tamano reportado en Hugging Face, lo que puede indicar metadatos incompletos; verificar la descarga real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PatnaikAshish/SobbieTTS
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Fonemizador dizione: https://github.com/n4ze3m/dizione
- Video de demostracion: https://huggingface.co/PatnaikAshish/SobbieTTS/resolve/main/SobbieTTS.mp4
