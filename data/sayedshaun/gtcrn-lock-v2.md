# SayedShaun/GTCRN-Lock-V2

## Resumen

GTCRN-Lock-V2 es un modelo de aislamiento de voz en tiempo real orientado a reuniones y llamadas en linea, desarrollado por el usuario de Hugging Face SayedShaun. A diferencia de los reductores de ruido convencionales, que conservan cualquier voz que detectan, este modelo se "bloquea" en una voz concreta: aprende la del usuario a partir de unos 3 segundos de muestra y atenua el ruido de fondo, las multitudes y las voces de otras personas cercanas.

El modelo tiene 2.0M de parametros y se distribuye en formato ONNX (8 MB el modelo principal mas 29 MB el modelo de huella vocal), con codigo Python y soporte para navegador. Esta disenado para funcionar en una sola CPU en tiempo real, con un retardo de 32 ms en Python y 80 ms en Chrome, y sin necesidad de GPU. El consumo de CPU medido en un nucleo de un i9-14900K es del 4% en Python y del 9% en Chrome.

Su relevancia radica en que combina extraccion de hablante objetivo y supresion de ruido en un unico modelo pequeno, procesando audio localmente (16 kHz, mono) y sin ataduras de idioma, ya que se entreno con 1.174 horas de audio en 51 idiomas. Se publica bajo licencia CC BY-SA 4.0 para el modelo y MIT para el codigo, y esta basado en la arquitectura GTCRN de Xiaobin-Rong, aunque no es una version oficial de dicha arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GTCRN (basada en GTCRN de Xiaobin-Rong) con bloqueo de voz; detalles completos en ARCHITECTURE.md |
| Parametros totales | 2.0M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio a 16 kHz, mono; procesamiento por ventanas de 320 muestras en el ejemplo) |
| Tipos de cuantizacion | ONNX (8 MB modelo principal + 29 MB modelo de huella vocal); no se especifican cuantizaciones |
| Idiomas soportados | No atado a un idioma; entrenado con audio en 51 idiomas |
| Licencia | Modelo: CC BY-SA 4.0; codigo: MIT |
| Formato de pesos | ONNX (carpeta models/), PyTorch (carpeta pytorch/) |

## Arquitectura y entrenamiento

GTCRN-Lock-V2 se basa en la arquitectura GTCRN del proyecto de Xiaobin-Rong, que el autor describe como modelo pequeno de aislamiento de voz en tiempo real. El sistema completo incluye, segun la figura del model card, un sistema global, un eliminador de ruido y un comprobador de hablante. El modelo aprende la voz del usuario a partir de unos 3 segundos de audio y la usa como referencia para atenuar el resto de fuentes sonoras, incluyendo otras voces. La arquitectura detallada esta documentada en ARCHITECTURE.md del repositorio.

El entrenamiento empleo 1.174 horas de audio en 51 idiomas, lo que explica su capacidad multilingue. El model card no indica el numero exacto de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. El modelo esta disenado para inferencia en tiempo real con un retardo de 32 ms en Python y 80 ms en Chrome, y con un consumo de CPU de un solo nucleo.

## Capacidades

- Aislamiento de voz objetivo: mantiene clara la voz del usuario y atenua ruido de fondo, cafes, multitudes y otras personas.
- Supresion de ruido ambiental en lugares ruidosos como cafes, oficinas compartidas y hogares concurridos.
- Extraccion de hablante objetivo mediante una muestra de 3 segundos de voz (`model.stream(sample)`).
- Modo sin muestra (`model.live()`): conserva la primera voz que detecta.
- Procesamiento de audio en tiempo real por fragmentos de 320 muestras (16 kHz, mono).
- Inferencia local en CPU, sin GPU, tanto en Python como en el navegador.
- Independencia de idioma: entrenado con audio en 51 idiomas.
- Integracion en navegador mediante el modulo `web/gtcrn-lock.mjs`, con `lockVoice`, `lock.relearn()` y `lock.stop()`.
- Salida de audio limpio para reenviar por WebRTC, reproducir o grabar.

## Casos de uso

- Llamadas y reuniones online en entornos ruidosos: el modelo mantiene la voz del usuario y atenua el ruido de fondo, lo que mejora la inteligibilidad en cafes u oficinas compartidas.
- Atencion al cliente y soporte remoto: se puede integrar en el flujo de audio del agente para suprimir ruido de fondo sin depender de la GPU ni de la nube, con retardo de 32-80 ms.
- Comunicacion por WebRTC en el navegador: el modulo `web/gtcrn-lock.mjs` permite obtener el flujo limpio (`lock.stream`) para reenviarlo directamente por WebRTC o grabarlo, sin salir del navegador.
- Grabacion y limpieza de llamadas: con `model.isolate(call, sample)` se limpian grabaciones de 16 kHz mono a partir de una muestra de voz del hablante objetivo.
- Aplicaciones de accesibilidad y comunicacion personal: personas en entornos ruidosos pueden usar el aislamiento de voz para mantener llamadas mas claras en dispositivos de baja potencia.
- Procesamiento local con privacidad: al ejecutarse en CPU y en el navegador sin enviar audio a servidores, es adecuado para aplicaciones que exigen procesamiento en el dispositivo.
- Integracion en pipelines de audio en Python: puede encadenarse en procesos de limpieza de audio o preprocesado de voz para sistemas de reconocimiento o transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los datos de rendimiento operativo disponibles, que no son benchmarks de calidad, son:

| Metrica | Python | Chrome |
|---|---|---|
| Uso de CPU (un nucleo, i9-14900K) | 4% | 9% |
| Retardo | 32 ms | 80 ms |
| Muestra de voz requerida | 3 s (opcional) | No requerida |
| Tasas de audio | 16 kHz, mono | 16 kHz, mono |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en consumer GPU: no aplica por no requerir GPU; funciona en CPU de escritorio.
- Opciones de despliegue: ONNX Runtime en Python (`onnxruntime`) y navegador (Chrome); tambien dispone de pesos PyTorch en la carpeta `pytorch/`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 32 ms de retardo en Python y 80 ms en Chrome; consumo de CPU del 4% y 9% respectivamente en un nucleo de un i9-14900K. No se informa del throughput ni de latencia en otros procesadores.
- Tamano de descarga: 8 MB modelo principal + 29 MB modelo de huella vocal.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de extraccion de hablante objetivo en tiempo real y ONNX de tamano similar. Por ello, la comparativa no esta disponible.

## Limitaciones y advertencias

- La voz del usuario puede bajar su nivel momentaneamente si habla durante mucho tiempo sin pausas.
- Otras voces, mientras el usuario esta en silencio, se atenuan pero pueden filtrarse, especialmente si son similares a la voz del usuario.
- El caso mas dificil es aquel en el que alguien habla simultaneamente al usuario: pueden perderse muchas palabras.
- No es una version oficial de GTCRN, sino una derivacion del autor.
- Requiere audio a 16 kHz mono; el model card no documenta soporte para otras tasas de muestreo.
- Riesgo de alucinacion no aplica en el mismo sentido que en modelos de texto, pero el modelo puede producir artefactos o distorsiones en el audio frente a solapamiento de voces; el model card advierte de perdida de palabras en ese escenario.
- Licencia del modelo: CC BY-SA 4.0, que exige atribucion y compartir bajo la misma licencia las adaptaciones; el codigo es MIT. Hay que revisar las obligaciones concretas antes de un uso comercial.
- No se especifican sesgos conocidos ni limitaciones por idioma en la informacion disponible.
- El numero de descargas y likes es 0, lo que indica un modelo muy reciente y sin validacion de la comunidad.
- El directorio establece creacion el 2026-12-28 y actualizacion el mismo dia; el modelo no tiene historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SayedShaun/GTCRN-Lock-V2
- Arquitectura: ARCHITECTURE.md dentro del repositorio
- Creditos y fuentes: CREDITS.md dentro del repositorio
- Licencia del modelo: LICENSE dentro del repositorio
- Licencia del codigo: LICENSE-CODE dentro del repositorio
- Proyecto GTCRN original: https://github.com/Xiaobin-Rong/gtcrn
