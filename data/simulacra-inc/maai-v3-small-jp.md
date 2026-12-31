# simulacra-inc/maai-v3-small-jp

## Resumen

MaAI v3 small (Japanese) es una conversión no oficial a GGUF de tres modelos de predicción de dinámica conversacional desarrollados por el equipo MaAI de la Universidad de Kioto. El paquete reúne en un único fichero la predicción de turnos de palabra, la predicción de backchannels (interjecciones como «うん») y la predicción de asentimientos con la cabeza, todo orientado a diálogo hablado en japonés. Cada 80 ms el modelo estima qué proporción de voz se espera del sistema en los próximos 0,72 s, la probabilidad de que emita un backchannel en medio segundo y la probabilidad de que asienta según el tipo de asentimiento.

La relevancia de esta conversión es de despliegue: mientras que los checkpoints originales de MaAI están pensados para ejecutarse en Python con PyTorch, esta versión los empaqueta en un GGUF de 17,3 MB con cuantización int8 (encoder en float16) que el runtime `chibi-runtime` ejecuta directamente en el navegador. El modelo tiene 14.523.662 parámetros y procesa audio a 16 kHz en tramas de 80 ms, lo que lo hace viable en tiempo real en cliente sin GPU dedicada.

No es un modelo generativo de lenguaje: es un sistema de proyección de actividad de voz (VAP) que actúa como componente de un sistema de diálogo mayor, aportando la capa de gestión de turnos y señales de escucha activa. Nada fue entrenado para este repositorio; se trata de una conversión de pesos de los checkpoints publicados por MaAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CPC_audio (representación auto-supervisada de audio) + cabezas de predicción VAP para turnos, backchannels y asentimientos |
| Parametros totales | 14.523.662 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; opera en ventanas de audio con paso de 80 ms y horizonte de predicción de 0,72 s |
| Tipos de cuantizacion | int8 para los modelos, float16 para el encoder |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF con el layout propio de chibi-runtime (no compatible con otros programas GGUF) |

## Arquitectura y entrenamiento

El sistema combina tres modelos VAP entrenados por el equipo MaAI: predicción de turnos (`vap_v3_small_mc_jp_kyoto.pt`), predicción de tipo de backchannel (`vap_bc_type_v3_small_jp.pt`) y predicción de asentimientos (`vap_nod_v3_small_mc_jp.pt`). Todos comparten el encoder de CPC_audio (`60k_epoch4-d0f474de.pt`), un extractor de representaciones de audio preentrenado de forma no supervisada descrito en el paper de Rivière et al. (ICASSP 2020). Sobre esas representaciones, las cabezas VAP predicen continuamente señales de actividad de voz futura y el comportamiento del interlocutor.

La conversión reduce los tres modelos y su encoder a un único fichero GGUF de 17,3 MB, cuantizando a int8 con el encoder en float16. La validación se hizo sobre 266 s de conversación en japonés comparando la salida de la librería oficial de MaAI en float32 con la del fichero convertido: la diferencia máxima es de 0,020 en las salidas de turnos (`now`, `future`, `ends`, `speaks`), 0,015 en `voice`, 0,007 en `backchannel`, 0,006 en `kinds` y 0,008 en `nods`, con errores medios por debajo de 0,0014. No se publica información sobre datos de entrenamiento (número de tokens o horas de audio, composición del corpus ni si hubo ajuste con RLHF/DPO) en la información disponible.

## Capacidades

- Predicción de turno de palabra: devuelve la proporción de voz esperada del sistema en los próximos 0,72 s (`now`) a partir de tramas de audio de 80 ms.
- Predicción de backchannel: probabilidad de que el sistema emita un backchannel en medio segundo, y clasificación en ocho tipos de interjección.
- Predicción de asentimientos: probabilidad de asentimiento desglosada por tipo de asentimiento (`nods.short`, etc.).
- Procesamiento de audio a 16 kHz con entrada en `Float32Array` normalizado en el rango -1..1.
- Ejecución en tiempo real en navegador mediante `chibi-runtime` 0.8.0 o posterior.
- Soporte exclusivo para japonés; no hay capacidades multilingües.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni agentes: es un componente de señal de diálogo hablado.

## Casos de uso

- Gestión de turnos en agentes de voz en tiempo real: el modelo permite a un asistente conversacional decidir cuándo tomar la palabra y cuándo escuchar, usando `now` con un horizonte de 0,72 s para evitar interrupciones y silencios incómodos.
- Interjecciones y escucha activa en japones: la probabilidad de backchannel en medio segundo y su clasificación en ocho tipos permiten emitir «うん», «そうですね» u otras interjecciones en el momento adecuado, mejorando la naturalidad percibida.
- Asentimientos gestuales para avatares y robots sociales: `nods` por tipo sirve para activar animaciones sincronizadas en un avatar o movimiento de cabeza en un robot de compañía durante una conversación.
- Integración en navegador sin backend de inferencia: al ser un GGUF int8 de 17,3 MB ejecutado por `chibi-runtime`, puede desplegarse completamente en cliente en una aplicación web de atención al cliente con voz, sin coste de GPU en servidor.
- Sistemas de diálogo para kioscos y robots de campo en japonés: los papers de MaAI documentan experimentos de campo con robots de diálogo en entornos reales; este paquete permite desplegar la capa de turnos y backchannels en hardware de borde.
- Análisis y evaluación de conversaciones grabadas: procesar audio de 16 kHz en tramas de 80 ms para anotar turnos, interjecciones y asentimientos de un interlocutor en corpus de diálogo japonés.
- Componente de un pipeline de diálogo híbrido: combinado con un ASR y un LLM generativo, el modelo aporta la capa temporal que los LLM basados en texto no resuelven, sincronizando la generación de respuesta con el turno real del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación publicada en la model card es la comparación numérica entre la librería original de MaAI en float32 y el GGUF convertido sobre 266 s de conversación en japonés:

| Output | Diferencia máxima | Diferencia media |
|---|---|---|
| `now`, `future`, `ends`, `speaks` | 0,020 | 0,0014 |
| `voice` | 0,015 | 0,0004 |
| `backchannel` | 0,007 | 0,0006 |
| `kinds` | 0,006 | 0,0006 |
| `nods` | 0,008 | 0,0006 |

## Requisitos de hardware

- Tamaño del artefacto: 17,3 MB (int8 con encoder float16), 14,52 M de parámetros; cabe en cualquier dispositivo con unos pocos cientos de megaoctetos de RAM libres.
- GPU recomendada: ninguna; está diseñado para ejecutarse en CPU, incluido el navegador.
- Cabe en GPU consumer: sí, trivialmente (no es necesario); también en móvil y en hardware de borde.
- Despliegue: `chibi-runtime` 0.8.0 o posterior, ejecutado en navegador vía módulo `chibi-runtime/maai` con `load` y `step`. El GGUF usa el layout propio de chibi-runtime, por lo que no es cargable con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; el diseño opera con paso de 80 ms (12,5 tramas por segundo) y horizonte de 0,72 s, lo que fija el presupuesto de tiempo real por trama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simulacra-inc/maai-v3-small-jp | 14,52 M | Tramas de 80 ms, horizonte 0,72 s | Turnos, backchannels y asentimientos en japonés | MIT | GGUF para chibi-runtime (navegador) |
| maai-kyoto/vap_jp_kyoto | No disponible | Tramas de 80 ms | Predicción de turnos en japonés | MIT | Checkpoints PyTorch (.pt) |
| maai-kyoto/vap_bc_type_jp | No disponible | Tramas de 80 ms | Predicción de backchannel por tipo en japonés | MIT | Checkpoints PyTorch (.pt) |
| maai-kyoto/vap_nod_jp | No disponible | Tramas de 80 ms | Predicción de asentimientos en japonés | MIT | Checkpoints PyTorch (.pt) |

La comparativa relevante es frente a los propios checkpoints originales de MaAI: este paquete no añade capacidades, sino que consolida los tres modelos en un fichero int8 ejecutable en navegador con diferencias numéricas máximas de 0,020 respecto a la librería float32. No se dispone de datos de modelos VAP alternativos en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido al japonés: todas las predicciones (turnos, tipos de backchannel, asentimientos) están entrenadas sobre conversación en japonés y no se garantiza su validez en otros idiomas.
- No es un modelo generativo: no produce texto ni respuestas; solo estima probabilidades de eventos conversacionales y debe integrarse con un ASR y un sistema de diálogo.
- Conversión no oficial: nada fue entrenado para este repositorio; se trata de pesos cuantizados de checkpoints de MaAI y de CPC_audio. Los errores de cuantización documentados (máximo 0,020 en turnos) son acumulativos al uso en producción.
- Incompatibilidad de formato: el GGUF sigue el layout propio de chibi-runtime y no puede cargarse con llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de versión: requiere `chibi-runtime` 0.8.0 o posterior; versiones anteriores no garantizan la carga del fichero.
- Sin datos de entrenamiento publicados en esta ficha: no se dispone de composición de dataset, horas de audio ni método de ajuste, por lo que los sesgos específicos del corpus no son auditables a partir de la información disponible.
- Riesgo de predicción errónea en entornos ruidosos: aunque los papers de MaAI abordan la robustez al ruido, no se publican métricas de esta conversión concreta en condiciones de campo.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar los avisos de copyright de MaAI Development Team y de Facebook, Inc. y sus afiliados, incluidos en el fichero `LICENSE`.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de backchannel y asentimiento pueden disparar respuestas socialmente inapropiadas si se usan con umbrales no calibrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simulacra-inc/maai-v3-small-jp
- Repositorio MaAI: https://github.com/MaAI-Kyoto/MaAI
- Runtime chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Conversión de referencia: https://github.com/simulacra-inc/chibi-runtime/tree/main/reference/maai
- Checkpoint de turnos: https://huggingface.co/maai-kyoto/vap_jp_kyoto
- Checkpoint de backchannels: https://huggingface.co/maai-kyoto/vap_bc_type_jp
- Checkpoint de asentimientos: https://huggingface.co/maai-kyoto/vap_nod_jp
- Encoder CPC_audio: https://github.com/facebookresearch/CPC_audio
- Paper VAP (turnos, IWSDS 2024): https://arxiv.org/abs/2401.04868
- Paper de sistema de turnos robusto al ruido (2025): https://www.arxiv.org/abs/2503.06241
- Paper de backchannels (NAACL 2025): https://aclanthology.org/2025.naacl-long.367/
- Paper del encoder CPC_audio (ICASSP 2020): https://arxiv.org/abs/2002.02848
