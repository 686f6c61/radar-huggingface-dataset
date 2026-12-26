# rafiki-ai-paneotech/voxcpm2-swahili-in-rafiki-ai

## Resumen

`rafiki-ai-paneotech/voxcpm2-swahili-in-rafiki-ai` no es un modelo con pesos, sino una ficha de notas de uso publicada por Rafiki AI (PANEOTECH PTY LTD) sobre el modelo de síntesis de voz **openbmb/VoxCPM2** de OpenBMB, revisado para generar respuestas habladas en kiswahili. El repositorio documenta una evaluación comparativa frente a Resemble AI Chatterbox Multilingual V3 y las reglas de gobernanza de voces que aplica el equipo.

El interés práctico está en que aporta mediciones reproducibles de inteligibilidad en kiswahili mediante un bucle de ida y vuelta (síntesis TTS y posterior transcripción con un ASR), un caso poco cubierto en las fichas habituales de modelos de voz. VoxCPM2 obtiene un 3,8 % de CER en ese bucle con siete clips, frente al 16,9-19,5 % de Chatterbox Multilingual V3 y el 8,2 % de referencia de voz humana real (FLEURS sw_ke).

La revisión medida es `7936080b`, con licencia Apache-2.0, y el estado declarado por el autor es "recomendado, no servido": todavía no se ha ejecutado en GPU ni se ha realizado una revisión de escucha por hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; arquitectura interna de VoxCPM2 no detallada en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la medición propia usó float32) |
| Idiomas soportados | kiswahili (sw) y inglés (en); el kiswahili figura entre los idiomas de la ficha de VoxCPM2 |
| Licencia | Apache-2.0 (código y pesos de VoxCPM2, según su ficha; no gated, uso comercial permitido). El texto y las cifras de este repositorio también se publican bajo Apache-2.0 por PANEOTECH PTY LTD |
| Formato de pesos | no disponible (este repositorio no contiene pesos) |

Datos adicionales del repositorio: pipeline `text-to-speech`, revisión medida `7936080b`, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna de VoxCPM2 (tipo de red, tamaño de parámetros, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO). Lo único documentado a nivel técnico es el procedimiento de evaluación propio: síntesis de frases de comercio en kiswahili sobre un servidor CPU compartido de 4 hilos en float32, seguida de transcripción con Omnilingual ASR 300M int8, y cálculo de CER y WER del bucle completo. El RTF se define como tiempo de síntesis dividido por la duración del audio en esa CPU.

Sí se detallan aspectos de empaquetado y de diseño de voces: el paquete `voxcpm` declara una dependencia (`funasr`, que a su vez arrastra `kaldiio`) cuya licencia permite solo evaluación interna; la síntesis de VoxCPM2 no la importa, por lo que el autor instala `voxcpm` sin dependencias y verifica su ausencia. En cuanto a voces, se emplea una voz sintética generada únicamente a partir de una descripción textual ("An adult East African woman, warm, clear and friendly voice, calm medium pace"), sin grabación de persona real, o bien locutores contratados con consentimiento y licencia por escrito.

## Capacidades

- Síntesis de voz (text-to-speech) en kiswahili y en inglés, con salida de audio natural para respuestas habladas.
- Diseño de voz a partir de una descripción textual en lenguaje natural, sin necesidad de audio de referencia.
- Soporte de voces predefinidas y de voces sintéticas descritas por texto; la configuración de Rafiki AI bloquea los campos de voz o audio de referencia en el servicio en ejecución para impedir la clonación.
- Inteligibilidad elevada en kiswahili según la métrica de bucle cerrado (CER del 3,8 %), comparable a la de voz humana real en el mismo reconocedor (8,2 %).
- Sin capacidades de razonamiento, generación de texto, código, visión, tool calling ni agentes: es un modelo exclusivamente de conversión texto a audio.
- Limitación funcional conocida: los dígitos se leen mal; requiere preprocesado que convierta números a palabras (el autor usa `swahili-speech-numbers`).

## Casos de uso

- Respuestas habladas de agentes de atención al cliente en kiswahili: notas de voz devueltas al cliente generadas desde el texto de la respuesta del agente, con una voz fija por servicio y sin campos de clonación expuestos.
- Comercio y pedidos por voz en mercados kenianos: frases de tienda como precios y confirmaciones, siempre con los números escritos en palabras antes de la síntesis; el autor valida este escenario con frases de comercio en kiswahili.
- Preproducción de llamadas en directo: el modelo está pensado para una fase posterior de llamadas en vivo, pero requiere GPU para alcanzar una latencia aceptable (RTF aproximado de 0,3 en una RTX 4090 según la ficha de VoxCPM2).
- Generación de avisos y locuciones reproducibles con voz sintética: la voz única y fija por servicio evita problemas de identidad y de consentimiento en contenido publicado.
- Evaluación de calidad TTS en lenguas africanas: el patrón de medición (TTS y ASR de bucle, CER como métrica principal) sirve para comparar motores antes de desplegarlos en producción.
- Filtrado de modelos por licencia para uso comercial: el repositorio documenta alternativas descartadas (MMS-TTS en kiswahili y OmniVoice con pesos CC-BY-NC; voz Piper pública con permiso solo no lucrativo, educativo y de beneficio público; Kokoro sin voz en kiswahili), útil como criterio de selección.
- Localización de contenido en inglés y kiswahili con la misma tubería: la ficha indica que el modelo cubre ambos idiomas, aunque las mediciones propias se centran en kiswahili.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (síntesis en CPU de 4 hilos, float32 para VoxCPM2, transcripción con Omnilingual ASR 300M int8; CER y WER del bucle completo; RTF en CPU sobre todos los clips, incluido inglés):

| Motor y voz | Clips en kiswahili | CER bucle | WER bucle | RTF (CPU) | Memoria pico |
|---|---|---|---|---|---|
| VoxCPM2, voz diseñada desde descripción de texto | 7 | 3,8 % | 29,8 % | 97,6 | 14,8 GiB |
| Chatterbox Multilingual V3, voz integrada | 30 | 19,5 % | 93,1 % | 33,2 | 6,5 GiB |
| Chatterbox Multilingual V3, la misma voz sintética en kiswahili | 30 | 16,9 % | 82,0 % | 37,5 | 6,5 GiB |
| Referencia: voz humana real (FLEURS sw_ke) | 30 | 8,2 % | no disponible | no aplica | no disponible |

Notas del autor sobre estas cifras: el WER es severo para TTS en kiswahili porque una palabra unida cuenta como varios errores, de modo que el CER es la métrica más justa; la comparación de VoxCPM2 se hizo con 7 clips de frases distintas, por lo que el 3,8 % debe tomarse como primera lectura y no como puntuación consolidada. La ficha de VoxCPM2 indica un RTF de aproximadamente 0,3 en una RTX 4090, no medido por el autor en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no ha ejecutado el modelo en GPU. En CPU float32 se observó un pico de memoria de 14,8 GiB con VoxCPM2.
- GPU recomendadas: la ficha de VoxCPM2 reporta un RTF de aproximadamente 0,3 en una RTX 4090; no se detallan A100, H100 ni otros modelos.
- Cabe en GPU de consumo: presumiblemente sí en una RTX 4090 según el dato de RTF de la ficha del modelo, aunque el autor no lo ha verificado ni aporta requisitos de VRAM por cuantización.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). Se menciona el paquete `voxcpm` instalado sin dependencias para evitar `funasr`/`kaldiio`.
- Latencia y throughput: en CPU de 4 hilos el RTF es de 97,6 para VoxCPM2 y de 33,2-37,5 para Chatterbox Multilingual V3, ambos muy por debajo del tiempo real; una respuesta de dos frases tardaría minutos. En una RTX 4090, RTF de alrededor de 0,3 según la ficha del modelo base.

## Comparativa con modelos similares

| Modelo | Contexto / idiomas | Rendimiento en kiswahili (CER bucle) | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM2 (OpenBMB) | kiswahili entre los idiomas de su ficha; en y sw medidos | 3,8 % (7 clips) | Apache-2.0, no gated, uso comercial permitido | Pesos en `openbmb/VoxCPM2` |
| Chatterbox Multilingual V3 (Resemble AI) | multilingüe; 30 clips en sw en la medición | 16,9-19,5 % | MIT (código y pesos), no gated; marca de agua inaudible en cada salida | Pesos en `ResembleAI/chatterbox` |
| Meta MMS-TTS (kiswahili) | kiswahili | no medido (descartado por licencia) | CC-BY-NC, solo no comercial | Descartado |
| OmniVoice | no disponible | no medido (descartado por licencia) | CC-BY-NC, solo no comercial | Descartado |
| Piper, voz pública de kiswahili | kiswahili | no medido (descartado) | Dataset solo para uso no lucrativo, educativo y de beneficio público | Descartado |
| Kokoro | sin voz en kiswahili | no aplica | no disponible | Descartado por falta de cobertura |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código del modelo: es una ficha de notas de uso; los pesos deben descargarse de `openbmb/VoxCPM2` y seguir su licencia y tarjeta.
- Muestra insuficiente: las cifras de VoxCPM2 proceden de 7 clips de kiswahili (de 4 a 11 minutos cada uno en CPU). El 3,8 % de CER es una primera lectura, no una puntuación definitiva.
- No se ha realizado revisión de escucha por hablantes nativos: la inteligibilidad medida en un bucle máquina-TTS-ASR no equivale a pronunciación, tono y naturalidad percibidos.
- Validación restringida a una única voz sintética y a frases de comercio de estilo keniano; no se han probado otros dialectos ni textos largos.
- Los números se leen mal: es necesario escribir las cifras en palabras antes de sintetizar; el autor aporta el repositorio `swahili-speech-numbers` para ese paso.
- Estado de despliegue: recomendado, no servido. Sin GPU el modelo no es usable en producción; hasta entonces,Rafiki AI responde solo en texto.
- Riesgo de clonación de voz: la política del autor exige una voz fija por servicio, rechaza campos de voz o audio de referencia y prohíbe voces de clientes, personal sin contrato o figuras públicas mientras no exista consentimiento y licencia escritos.
- Obligaciones de la tarjeta del modelo: no suplantar identidad, no fraude, no desinformación y etiquetado explícito del audio generado por IA.
- Riesgo de licencia en la cadena de dependencias: el paquete `voxcpm` declara `funasr`, que arrastra `kaldiio`, con licencia limitada a evaluación interna; se recomienda instalarlo sin dependencias y comprobar que `kaldiio` no está presente.
- Consecuencia para productos: las alternativas con pesos más permisivos en estos escenarios (MMS-TTS en kiswahili, OmniVoice y la voz pública Piper) quedan fuera por restricciones no comerciales.
- Sesgos no documentados: la ficha no informa de sesgos demográficos ni de calidad en hablantes no kenianos.

## Enlaces

- Repositorio de la ficha: https://huggingface.co/rafiki-ai-paneotech/voxcpm2-swahili-in-rafiki-ai
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Alternativa comparada: https://huggingface.co/ResembleAI/chatterbox
- Reconocedor usado en la evaluación: https://huggingface.co/rafiki-ai-paneotech/omnilingual-asr-300m-in-rafiki-ai
- Normalizador de números a palabras en kiswahili: https://huggingface.co/rafiki-ai-paneotech/swahili-speech-numbers
- Índice de modelos abiertos para lenguas africanas: https://huggingface.co/datasets/rafiki-ai-paneotech/african-language-open-models
- Plataforma multilingüe de Rafiki AI: https://rafikiai.io/platform/multilingual.html
- Estudio de agentes de Rafiki AI: https://studio.rafikiai.io
- Otros enlaces de la búsqueda web (no relacionados con el modelo: música gospel y entradas de Wikipedia sobre "Rafiki"): https://www.youtube.com/watch?v=Y5U1QwWLNRA, https://www.youtube.com/watch?v=jPG12aC-Bug, https://fr.wikipedia.org/wiki/Rafiki_(Disney), https://fr.wikipedia.org/wiki/Rafiki_(film)
