# wybxc/IrodoriKit-DACVAE-CoreML

## Resumen

IrodoriKit DACVAE Core ML es un decodificador de audio estandar a 48 kHz en mono, empaquetado en formato Core ML para Apple Silicon. Lo publica el desarrollador wybxc bajo el paraguas del proyecto IrodoriKit y deriva de un checkpoint previo de AILogDev (Irodori-TTS-v5-Small-MF-CoreML). No incluye checkpoint de generacion de voz: es unicamente la etapa de decodificacion (DACVAE), por lo que puede usarse de forma independiente del resto del pipeline TTS.

El modelo convierte un latente de 32 canales en una onda de audio, con una relacion de 1920 muestras por frame latente. El repositorio ocupa unos 0.5 GB y se distribuye como un archivo comprimido con manifiesto de hashes y licencias de componentes. La relevancia actual es su despliegue nativo en macOS: se ejecuta con Core ML sobre CPU, Neural Engine y, opcionalmente, GPU, con tiempos de decodificacion de cuatro segundos de audio que bajan de 171,73 ms a 82,82 ms en M4 y de 113,63 ms a 73,57 ms en M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional por etapas (DACVAE decoder), empaquetada en grafos Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta 13-768 frames latentes por llamada; 1920 muestras de audio por frame) |
| Tipos de cuantizacion | FP32 en la etapa 0 y FP16 en las etapas 1-3; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (es un decodificador de audio, no un modelo linguistico) |
| Licencia | MIT y Apache 2.0 combinadas ("mit-and-apache-2.0"); ver NOTICE y LICENSES |
| Formato de pesos | Core ML (.mlmodelc / grafos compilados) empaquetados en standard-macos.tar.gz |

## Arquitectura y entrenamiento

Se trata de un decodificador DACVAE organizado en cuatro etapas secuenciales. La etapa 0 recibe un tensor Float32 `latent` de forma [1, frames, 32] con entre 13 y 768 frames por llamada y devuelve `out_0`. Las etapas 1, 2 y 3 usan `stage_input` y `stage_output` con ventanas FP16 [1, channels, 1, width]. La etapa 1 reduce de 1536 a 768 canales con anchos de ventana f13, f24 y f64 y factor de escala 12; la etapa 2 pasa de 768 a 384 con anchos 128 y 768 y escala 10; la etapa 3 pasa de 384 a 1 con anchos 576 y 1536 y escala 16. Las etapas 1 y 2 emplean convoluciones de dos taps con fases de salida intercaladas y requieren recortar el solapamiento antes de unir los resultados.

La asignacion de hardware recomendada es CPU para la etapa 0 y CPU + Neural Engine para las siguientes, con la opcion de dividir la etapa final en una instancia separada de CPU + GPU de ancho 1536. Core ML decide finalmente la ubicacion. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. El modelo se presenta como derivado de AILogDev v0.1.0 y el manifiesto registra compilador, fuente, version y entornos probados.

## Capacidades

- Decodificacion de latentes de audio a onda mono de 48 kHz con 1920 muestras por frame latente.
- Procesamiento por ventanas de 13 a 768 frames latentes, con recorte de solapamiento entre etapas.
- Ejecucion nativa en Apple Silicon mediante Core ML, con reparto de etapas entre CPU, Neural Engine y GPU.
- Uso independiente del resto del pipeline IrodoriKit: no requiere el checkpoint de generacion de voz.
- Verificacion de integridad mediante SHA-256 del archivo comprimido y hashes por grafo en manifest.json.
- Compatibilidad declarada con macOS 15.0 como deployment target.
- Capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes o multilingues: no disponibles (no aplican a este componente).

## Casos de uso

- Sintesis de voz en aplicaciones macOS: integrar el decodificador al final de un pipeline TTS para convertir latentes en audio reproducible, aprovechando la ejecucion en Neural Engine y la baja latencia medida en M4 y M5 Pro.
- Servidores locales de lectura de textos: cargar el decodificador en una app de escritorio de Apple Silicon para leer documentos en voz alta sin depender de la nube, dado que el repositorio ocupa 0.5 GB y funciona en macOS 15 o superior.
- Pruebas y depuracion de codecs neuronales: usar el decodificador como referencia para validar latentes generados por otros modelos y comparar la calidad de reconstruccion a 48 kHz.
- Herramientas de accesibilidad: generar avisos y descripciones habladas en tiempo real en equipos de sobremesa Apple, donde los tiempos de decodificacion de cuatro segundos de audio rondan los 73-83 ms en caliente.
- Prototipado de pipelines IrodoriKit: sustituir el checkpoint original por esta version Core ML para medir latencias reales antes de integrar una solucion completa.
- Investigacion en audio: usar las etapas como bloques separados para estudiar el efecto de las ventanas, el solapamiento y las convoluciones de dos taps en la reconstruccion.
- Despliegue en CI de artefactos de audio: automatizar la verificacion de hashes en manifest.json y el SHA-256 del archivo comprimido antes de empaquetar modelos en una app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas mediciones aportadas son de latencia del decodificador para cuatro segundos de entrada sintetica:

| Dispositivo | Tiempo mediano en caliente antes | Tiempo mediano en caliente despues |
|---|---|---|
| Apple M4 | 171,73 ms | 82,82 ms |
| Apple M5 Pro | 113,63 ms | 73,57 ms |

Estas mediciones usan nueve ensayos rotados por longitud y no comparten GPU.

## Requisitos de hardware

- Plataforma objetivo: computadores Apple Silicon con macOS 15.0 o superior.
- Memoria: el repositorio ocupa 0.5 GB en disco; no se detalla el consumo de VRAM o memoria unificada en inferencia.
- Reparto de ejecucion: etapa 0 en CPU; etapas 1-3 en CPU + Neural Engine; etapa final opcionalmente en una instancia separada de CPU + GPU con ancho 1536.
- Equipos probados: Apple M4 con macOS 26.7.3, M5 Pro con macOS 27.3 y un Apple M1 virtualizado en macOS 15.8.3.
- Latencia medida: 82,82 ms (M4) y 73,57 ms (M5 Pro) para cuatro segundos de audio en caliente.
- Opciones de despliegue: Core ML a traves de la libreria coreml; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Reparto de GPU: las mediciones indicadas se obtuvieron sin compartir GPU; el autor advierte de que la colocacion en el dispositivo y el redondeo FP16 afectan a los resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wybxc/IrodoriKit-DACVAE-CoreML | Decodificador DACVAE en Core ML | no disponible | 13-768 frames latentes por llamada | MIT + Apache 2.0 | Hugging Face |
| AILogDev/Irodori-TTS-v5-Small-MF-CoreML | Checkpoint TTS completo en Core ML (origen) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos publicados de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de generacion de voz: solo decodifica latentes; requiere un generador externo para obtener el audio final.
- Salida limitada a audio mono a 48 kHz; no se documenta soporte estereo ni otras frecuencias.
- Ventana maxima de 768 frames latentes por llamada, lo que obliga a trocear entradas largas.
- El uso de FP16 en las etapas 1-3 introduce redondeo, segun advierte el propio autor.
- La colocacion de etapas en CPU, Neural Engine o GPU depende de Core ML y puede variar entre versiones de macOS.
- El deployment target es macOS 15.0; la version 15.0 no se probo de forma independiente, solo la 15.8.3 virtual.
- Licencia "other" con componente MIT y Apache 2.0: es obligatorio conservar NOTICE y LICENSES al redistribuir.
- No se documentan sesgos, riesgo de alucinacion ni idiomas, porque el componente no procesa texto.
- No hay datos publicados de benchmarks ni de calidad perceptual del audio reconstruido.

## Enlaces

- Hugging Face: https://huggingface.co/wybxc/IrodoriKit-DACVAE-CoreML
- NOTICE y licencias: https://huggingface.co/wybxc/IrodoriKit-DACVAE-CoreML/blob/main/NOTICE
- Implementacion de referencia: https://github.com/Wybxc/IrodoriKit/blob/e5ec414/Sources/IrodoriKit/Codec/StandardDecoder.swift
- Mediciones de rendimiento: https://github.com/Wybxc/IrodoriKit/blob/e5ec414/Docs/Performance/Decoder.md
- Repositorio IrodoriKit: https://github.com/Wybxc/IrodoriKit
- Checkpoint de origen: https://huggingface.co/AILogDev/Irodori-TTS-v5-Small-MF-CoreML/tree/4dfcd5888e17ae8158e746dd6441a4103da42e63
- Ejecucion de CI en M1 virtual: https://github.com/Wybxc/IrodoriKit/actions/runs/51611411382
