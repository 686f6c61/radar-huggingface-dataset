# tetiai/euphon-vad-r-coreml

## Resumen

Euphon VAD-R for Core ML es la conversion a formato Core ML del modelo Euphon VAD-R 1.1.1, desarrollado por TetiAI S.r.l. (Milan). Se trata de un modelo especializado en deteccion de actividad de voz (VAD) y gestion de turnos de conversacion para agentes de voz, que no genera texto sino que produce, cada 20 ms, cuatro probabilidades independientes: si el usuario esta hablando, si ha terminado su turno, si una interrupcion sobre el agente es real y si encaja una reaccion breve (backchannel), ademas de una salida auxiliar sobre paralinguistica.

La version Core ML mantiene los mismos pesos y salidas que el modelo original en ONNX fp32, con una diferencia maxima en probabilidades de 0.004 en la variante int8 y por debajo de 0.000001 en float32. Esta pensado para ejecutarse en iOS 17 y macOS 14 o posteriores sobre Apple Silicon, con un coste de 6,1-6,2 ms por cada 20 ms de audio procesado, lo que permite inferencia en tiempo real en dispositivo.

Su relevancia radica en que resuelve un problema especifico de los agentes de voz en produccion: la deteccion fiable de fin de turno, barge-in y backchannel en streaming, con un modelo pequeno (8,1 MB en int8) que cabe en movil y no requiere nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con estado (ring buffer de cache KV de 40 x 4 x 249 x 64 y memoria de 1 x 3 x 64); arquitectura base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; procesa ventanas de 40 ms (640 muestras a 16 kHz) con estado persistente de 249 slots |
| Tipos de cuantizacion | int8 (8,1 MB) y float32 (26,5 MB) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage); modelo base en ONNX fp32 |

## Arquitectura y entrenamiento

El modelo es una red con estado disenada para inferencia en streaming: el llamador mantiene un ring buffer `cache` de forma 40 x 4 x 249 x 64, un vector `age` de 1 x 249 y una `memory` de 1 x 3 x 64. En cada paso de 20 ms se introducen los ultimos 40 ms del microfono (tras cancelacion de eco) y del audio que reproduce el agente, ambos a 16 kHz, y el modelo devuelve las probabilidades `vad`, `eot`, `barge_in`, `backchannel` y `para`, junto con `kv` y `new_memory` para actualizar el estado. La arquitectura interna concreta (transformer, SSM u otra) no se detalla en la informacion disponible.

Los datos de entrenamiento, el numero de tokens y el procedimiento de ajuste (RLHF, DPO, etc.) no se especifican en la model card; se remite a la model card del modelo original Euphon VAD-R. La innovacion destacable es la exposicion explicita del estado recurrente al llamador, lo que permite ejecutar el modelo paso a paso en Core ML sin gestion interna de estado, y la conversion fiel a los pesos originales con perdida despreciable en float32.

## Capacidades

- Deteccion de actividad de voz (VAD): probabilidad de que el usuario este hablando, cada 20 ms.
- Deteccion de fin de turno (end-of-turn): probabilidad `eot`, con regla de uso tras 600 ms de silencio y umbral 0.35.
- Deteccion de barge-in: mientras ambos hablan, probabilidad de que la interrupcion sea real, con umbral 0.70 sostenido 200 ms.
- Deteccion de backchannel: probabilidad de que encaje una reaccion breve, con umbral 0.40.
- Paralinguistica: salida `para` para risa, voz elevada, susurro y pausa llena.
- Procesamiento en streaming con estado persistente, apto para conversaciones multi-turno.
- Entrada dual de audio: microfono del usuario y audio reproducido por el agente, para distinguir eco de interrupcion real.
- Multilingue.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.

## Casos de uso

- Agentes de voz en movil (iOS/macOS): el modelo se integra en Xcode como `.mlpackage` y se invoca cada 20 ms para decidir cuando el asistente debe tomar la palabra, con 8,1 MB en int8 y 6,1 ms de latencia por paso, lo que permite ejecucion completamente en dispositivo.
- Deteccion de fin de turno en asistentes conversacionales: usar `eot` tras 600 ms de silencio con umbral 0.35 evita cortar al usuario a mitad de frase y reduce la latencia percibida al no esperar silencios largos fijos.
- Gestion de barge-in en llamadas con sintesis de voz: comparar el audio del microfono con el del agente y aplicar el umbral 0.70 durante 200 ms permite distinguir una interrupcion real de un eco residual o ruido de fondo.
- Backchannel en agentes de escucha activa: la salida `backchannel` con umbral 0.40 indica cuando insertar un "si", "vale" o similar sin interrumpir el flujo del usuario.
- Atencion al cliente telefonica automatizada: el estado persistente de 249 slots (unos 5 segundos de historial a 20 ms por paso) mantiene coherencia en conversaciones multi-turno con cambios rapidos de hablante.
- Transcripcion con segmentacion precisa: usar `vad` como compuerta previa a un ASR en pipelines de voz a texto reduce coste computacional al no transcribir silencios y mejora la alineacion de turnos.
- Analisis de paralinguistica en entrevistas o call centers: la salida `para` (risa, voz elevada, susurro, pausa llena) permite etiquetar momentos relevantes en grabaciones o en tiempo real.

## Benchmarks y rendimiento

La model card proporciona medidas de fidelidad y latencia de la conversion, no benchmarks de precision del modelo VAD:

| Metrica | int8 | float32 |
|---|---|---|
| Tamano del paquete | 8,1 MB | 26,5 MB |
| Tiempo por 20 ms de audio | 6,1 ms | 6,2 ms |
| Diferencia maxima frente al original (ONNX fp32) | 0,004 | por debajo de 0,000001 |

Medido con Core ML en macOS 15 sobre Apple Silicon (maquina virtual), con 12 s de audio de prueba de dos canales; las diferencias son sobre probabilidades de salida. No se han publicado resultados de benchmarks de precision (F1, AUC, tasa de falsos positivos) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 8,1 MB para el paquete int8 y 26,5 MB para float32; no requiere GPU dedicada.
- Hardware objetivo: Apple Silicon (iOS 17 y macOS 14 o posteriores); no hay versiones para CUDA, ROCm ni CPU x86 en la informacion disponible.
- Cabe en cualquier dispositivo Apple compatible, incluidos iPhone y iPad recientes; no aplica a GPU consumer NVIDIA/AMD.
- Despliegue: Core ML en Xcode (Swift) o el paquete Python `euphon_vadr_coreml` en macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia: 6,1-6,2 ms por cada 20 ms de audio, es decir, aproximadamente 3,2 veces mas rapido que tiempo real en el entorno medido.
- Throughput: no disponible de forma explicita; se deduce del dato anterior que un nucleo puede procesar mas de 3 flujos en tiempo real, aunque no se confirma en la informacion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/ventana | Licencia | Plataforma |
|---|---|---|---|---|---|
| Euphon VAD-R Core ML (este) | VAD + turn-taking + barge-in + backchannel | 8,1 MB int8 / 26,5 MB fp32 | 40 ms por paso, estado de 249 slots | Apache 2.0 | Core ML (iOS/macOS) |
| Euphon VAD-R (original) | Igual, en ONNX | no disponible | Igual | Apache 2.0 | ONNX (multiplataforma) |
| Silero VAD | VAD binario | ~2 MB | ventana fija | MIT (segun version) | ONNX, PyTorch |
| WebRTC VAD | VAD energetico | <1 MB | tramas de 10-30 ms | BSD | C/C++ multiplataforma |

La comparativa con Silero VAD y WebRTC VAD se ofrece como referencia de categoria; no se dispone de datos de benchmarks comparativos en la informacion proporcionada. La diferencia principal de Euphon VAD-R frente a VAD clasicos es que no solo detecta voz, sino tambien fin de turno, barge-in y backchannel con entrada dual de audio.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo, razonamiento ni respuestas; solo probabilidades de eventos de voz.
- Los umbrales recomendados (0.35 para `eot`, 0.70 para `barge_in`, 0.40 para `backchannel`) son especificos del modelo y pueden requerir ajuste segun el entorno acustico.
- Requiere cancelacion de eco previa en la senal del microfono; sin ella, la distincion entre eco del agente e interrupcion real puede degradarse.
- Dependencia de plataforma: solo Core ML en iOS 17 y macOS 14 o posteriores; no hay builds para Linux, Windows ni Android en la informacion disponible.
- El modelo base esta entrenado para audio a 16 kHz mono; otras frecuencias o canales requieren remuestreo previo.
- No se detallan sesgos, tasas de alucinacion (no aplica en sentido generativo) ni evaluacion por idioma; la etiqueta "multilingue" no viene acompanada de metricas por lengua.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el informe tecnico (DOI 10.5281/zenodo.25344354) segun indica el autor.
- La model card remite al modelo original para resultados, limitaciones y datos de entrenamiento; esta ficha no cubre esos detalles al no estar en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo reportado de 0.0 GB, lo que sugiere un paquete muy reciente o poco difundido.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/tetiai/euphon-vad-r-coreml
- Modelo base Euphon VAD-R: https://huggingface.co/tetiai/euphon-vad-r
- Reglas de decision (`logic.py`): https://huggingface.co/tetiai/euphon-vad-r/blob/main/runtime/euphon_vadr/logic.py
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25344354
