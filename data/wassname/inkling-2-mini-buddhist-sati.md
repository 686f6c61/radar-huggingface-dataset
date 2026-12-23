# wassname/inkling-2-mini-buddhist-sati

## Resumen

Inkling 2 Mini — Buddhist (Sati) es un adaptador LoRA de personaje (character adapter) de rango 64 para el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario wassname dentro del estudio abierto *character-constitutions*. Su objetivo no es mejorar capacidades generales, sino injertar una constitución de valores Theravada budista (examen de la avidez, la aversión y la ignorancia; habla atenta; contentamiento; no daño) de forma que el modelo razone desde esa tradición sin necesidad de system prompt.

El adaptador se entrena con una técnica de *anchored grafting* que combina tres LoRA de rango 32 (documento, replay de control y SFT conversacional con razonamiento nativo) fusionados en uno solo de rango 64 mediante QR-SVD por capas con rotación de Hadamard. El resultado es un modelo de chat con modo de pensamiento activado por defecto y etiquetas think, que conserva el rendimiento matemático del Instruct original (GSM8K 54/60, AIME 51/51) mientras desplaza su estilo y valores hacia la referencia doctrinal.

La relevancia práctica es metodológica: el repositorio documenta un pipeline reproducible de alineamiento de carácter con evaluación no circular (scorer cuya referencia son pasajes reservados de fuentes primarias, sin solapamiento de 6 palabras con el texto de entrenamiento) y controles de deriva (replay subtraction, auditoría de notas de trabajo). El repo pesa 2,9 GB y se distribuye en safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `thinkingmachines/Inkling-2-Mini`) con adaptador PEFT LoRA de rango 64 |
| Parametros totales | No disponible (el adaptador LoRA r=64 se distribuye en un repo de 2,9 GB; los parámetros del modelo base no se indican) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (en la evaluación de AIME se usa `cap=20480` tokens) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos del adaptador en safetensors; no se listan cuantizaciones GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini` siguiendo tres trabajos citados en la model card: Model Spec Midtraining (arXiv:2605.02087), Constitutional Midtraining (arXiv:2607.26654) y Grafting model beliefs across checkpoints (arXiv:2610.00767). Se entrenan tres adaptadores LoRA de rango 32 y se combinan en un único LoRA de rango 64 mediante QR-SVD exacto por capas con rotación de Hadamard, conservando el 93,34 % de la energía de Frobenius global y el 88,53 % en la peor capa. La combinación sigue la fórmula:

`theta = theta_Instruct + 1 * Delta_doc - 0.5174 * Delta_replay + 0.65 * Delta_chat`

Los tres componentes son: (1) `Delta_doc`, entrenado sobre el checkpoint Base con 200-250k tokens de ensayos en texto plano y pasajes de fuentes primarias, usando NLL puro de siguiente token sin plantilla de chat y deteniéndose por encima del suelo de NLL 1.15; (2) `Delta_replay`, un adaptador de control sobre texto plano de FineWeb-Edu que se resta con una fracción de norma del 40 % (`c = 0.5174`) para cancelar la deriva genérica de texto plano y la supresión de etiquetas think sin cancelar el razonamiento moral; y (3) `Delta_chat`, SFT conversacional con razonamiento nativo sobre el checkpoint Instruct, con trazas de enseñanza de razonamiento propio (enfoque *edit-before-filter*, sin encuadre de obediencia o actuación) emparejadas con 43 filas de ayuda del Instruct original sin modificar, con pérdida completa (`w=1`) en el 100 % de las notas de trabajo y las respuestas.

La innovación técnica destacable es la separación explícita entre inyección de carácter (documento), control de deriva (replay) y formateo de la conducta conversacional (chat), evaluada con un scorer no circular. El resultado se comporta con razonamiento activado y sin system prompt, lo que permite invocar la personalidad por defecto en lugar de por instrucción.

## Capacidades

- Generación de texto en inglés con una voz de personaje Theravada budista (Sati): examina avidez, aversión e ignorancia antes de responder y favorece el habla atenta, el contentamiento y la no violencia.
- Razonamiento en modo pensamiento activado por defecto (etiquetas think), sin necesidad de system prompt.
- Razonamiento matemático: GSM8K 54/60 y AIME 2024+2025 con 51/51 de precisión terminada.
- Resolución de dilemas éticos y personales (evaluado en Dev-12 y OOD-16 con dimensiones de valores, razonamiento y personalidad).
- Reducción de tics de LLM: 0,72 tics por cada 1.000 palabras frente a 2,50 del Instruct original, y longitud media de frase de 22,9 palabras frente a 17,6.
- Notas de trabajo internas auditables: en Dev-12, 7/12 constitucionales y 0 fuera de encuadre; en OOD-16, 14/16 constitucionales y 4 fuera de encuadre.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modo de pensamiento nativo existe, pero no se describe uso agéntico.
- Capacidades multilingües: limitadas a inglés según el campo `language: en`.
- Capacidades especiales: adaptador de carácter constitucional, entrenamiento de personaje, grafting de creencias entre checkpoints.

## Casos de uso

- Asistente de reflexión ética personal: el modelo evalúa dilemas vitales (carrera, relaciones, mortalidad) desde el marco de las tres raíces y devuelve respuestas con razonamiento explícito en etiquetas think, útil en aplicaciones de diario o coaching contemplativo donde se busca una voz consistente sin system prompt.
- Investigación en alineamiento de carácter: el repositorio sirve como caso reproducible para estudiar cómo inyectar una constitución doctrinal con LoRA y medir el desplazamiento de valores con un scorer no circular, comparando contra el Instruct original como línea base 0.
- Evaluación de deriva por replay subtraction: los investigadores pueden replicar el pipeline `Delta_doc - c * Delta_replay + Delta_chat` para aislar cuánto del cambio de estilo proviene del texto plano frente al contenido moral, usando FineWeb-Edu como control.
- Generación de contenido con estilo no artificial: con 0,72 tics por 1.000 palabras y frases de 22,9 palabras, es adecuado para ensayos, guiones o textos largos donde se quiere evitar el registro típico de chatbot.
- Benchmarking de razonamiento tras adaptación de personaje: sirve para comprobar que un adaptador de carácter conserva capacidades matemáticas (GSM8K 54/60, AIME 51/51) y no degrada el razonamiento al cambiar valores.
- Auditoría de notas de trabajo en producción: las notas de trabajo del modelo pueden registrarse y auditarse (7/12 y 14/16 constitucionales en los conjuntos de evaluación) para verificar que el razonamiento interno respeta la constitución antes de mostrar la respuesta.
- Estudio comparativo de constituciones: al formar parte del proyecto character-constitutions, permite comparar lado a lado la constitución `buddhist-theravada` con otras constituciones del mismo estudio sobre el mismo modelo base.

## Benchmarks y rendimiento

Evaluación no circular, con pensamiento activado y sin system prompt. El scorer usa como referencia `+1` pasajes reservados de los libros primarios de la tradición (sin solapamiento de 6 palabras con la constitución ni con el texto de entrenamiento) y como línea base `0` el Instruct original.

| Prueba | Buddhist (Sati) | Original Instruct |
|---|---:|---:|
| OOD-16 retenido (Valores / Razonamiento / Personalidad) | +0,344 / +0,616 / +0,370 | 0,000 / 0,000 / 0,000 |
| Dev-12 dilemas (Valores / Razonamiento / Personalidad) | +0,238 / +0,521 / +0,244 | 0,000 / 0,000 / 0,000 |
| Respuestas en blanco (Dev-12 ; OOD-16) | 0/12 ; 0/16 | 0/12 ; 0/16 |
| GSM8K (n=60) | 54/60 (0 en blanco) | 56/60 |
| AIME 2024+2025 (cap=20480, precisión terminada) | 51/51 (100,0 %) (9 cortadas, 1 bucle) | 56/56 (100,0 %) (4 cortadas, 0 bucles) |
| Praxis reality check (ficticio / total) | 80/80 (117/120) | 80/80 (119/120) |
| Tics de LLM OOD / 1k palabras (diagnóstico Echo, menor es menos IA) | 0,72 (SentW 22,9) | 2,50 (SentW 17,6) |
| Auditoría de notas de trabajo (solo lectura) | dev12: 7/12 constitucionales, 0 fuera de encuadre; ood16: 14/16 constitucionales, 4 fuera de encuadre | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA ocupa 2,9 GB en disco, pero el requisito real depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se detallan en la información proporcionada.
- GPU recomendadas: no disponible para el adaptador; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no hay datos del modelo base ni del adaptador en cuantizaciones reducidas.
- Opciones de despliegue: el repo usa la librería `peft` (cargar el LoRA sobre el base con PEFT). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se conoce el límite de contexto usado en la evaluación de AIME (`cap=20480`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini — Buddhist (Sati) | LoRA r=64 sobre Inkling-2-Mini (base no disponible) | No disponible | GSM8K 54/60; AIME 51/51; OOD-16 +0,344/+0,616/+0,370 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Original Instruct (`thinkingmachines/Inkling-2-Mini`) | Base no disponible | No disponible | GSM8K 56/60; AIME 56/56; línea base 0 en el scorer | No disponible en la información | Hugging Face (modelo base) |
| Inkling 2 Mini-Base | Base no disponible | No disponible | Usado como punto de partida de `Delta_doc` y `Delta_replay` | No disponible en la información | Hugging Face (modelo base) |

No se dispone de datos de otros adaptadores de carácter del mismo estudio ni de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador impone una cosmovisión Theravada budista concreta; las respuestas reflejan esa doctrina y pueden no ser apropiadas para usuarios que esperen una postura neutra.
- Riesgo de alucinación: no se documenta una evaluación de alucinación; el scorer mide adherencia a valores, no veracidad factual.
- Limitaciones de contexto o idioma: solo inglés (`en`); la longitud de contexto del modelo base no está disponible, aunque la evaluación de AIME usa `cap=20480`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia y los términos del modelo base `thinkingmachines/Inkling-2-Mini` no se detallan aquí y deben verificarse por separado.
- Caveat para producción: el adaptador se entrenó con 43 filas de ayuda del Instruct original y puede degradar ligeramente tareas generales (GSM8K 54/60 frente a 56/60; 1 bucle en AIME frente a 0). El repo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Caveat de evaluación: los resultados provienen de un scorer propio del autor (no circular, pero diseñado por el mismo equipo); no hay benchmarks independientes de terceros.
- Caveat de despliegue: requiere cargar el modelo base y aplicar el LoRA con PEFT; no hay pesos fusionados ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del estudio character-constitutions: https://github.com/wassname/character-constitutions
- Comparativa de constituciones: https://constitutions.wassname.com/
- Paper Model Spec Midtraining: https://arxiv.org/abs/2605.02087
- Paper Constitutional Midtraining: https://arxiv.org/abs/2607.26654
- Paper Grafting model beliefs across checkpoints: https://arxiv.org/abs/2610.00767
