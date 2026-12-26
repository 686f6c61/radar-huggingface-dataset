# novafamilybackup/nova-metro-qwen3-0.6b-litertlm

## Resumen
nova-metro-qwen3-0.6b-litertlm es un ajuste fino del modelo Qwen/Qwen3-0.6B de Alibaba Cloud, publicado por el usuario novafamilybackup para la aplicación de metro N 메트로. El modelo no calcula rutas: la aplicación obtiene estaciones, transbordos, distancia y tiempo con su propio motor y el modelo se limita a reescribir esos datos en frases cortas y claras en coreano (registro 해요체), comparar dos rutas y responder preguntas breves de seguimiento.

La relevancia de esta ficha es acotada: se trata de un modelo de 0,6 mil millones de parámetros cuantizado a int8 y empaquetado en formato `.litertlm` para ejecución en CPU en Android mediante LiteRT-LM, con una única lengua declarada (coreano) y un dominio muy restringido (información de transporte subterráneo). Su interés técnico está en servir como ejemplo de ajuste LoRA sobre un modelo pequeño para una tarea de reescritura con anclaje estricto a los datos proporcionados y en el descarte documentado de las variantes int4 por errores factuales.

El repositorio ocupa 0,6 GB, se distribuye con licencia Apache-2.0 (la misma del modelo base) y las etiquetas del autor la describen como modelo on-device para Android. No hay pipeline declarado en Hugging Face ni métricas de descargas o valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B); el autor no detalla capas ni dimensiones |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con dynamic_wi8_afp32; el autor descarta int4 por errores factuales |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); archivo `nova-metro-qwen3-0.6b-v2.litertlm`, 622.100.480 bytes, sha256 `e2cb433f2b98897bdae0f71ad1d57ee08299fbb8dac9a2443590357e54895024` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, y se ajusta mediante LoRA. La cuantización aplicada para el despliegue es dynamic_wi8_afp32 (pesos en int8), elegida tras comprobar que las variantes int4 introducían errores factuales como indicar "sin transbordo" en una ruta que sí lo requería. El artefacto resultante es un archivo `.litertlm` destinado al runtime LiteRT-LM de Google AI Edge, orientado a ejecución en CPU en Android.

Los datos de entrenamiento proceden del motor de rutas de la propia aplicación y de datos públicos de transporte subterráneo, sin datos personales según el autor. No se indican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste LoRA. La tarea está deliberadamente acotada: el modelo recibe un mensaje de sistema con reglas y un mensaje de usuario con bloques `[자료]` (datos) y `[할 일]` (tarea), y debe responder solo a partir de esa información, declarando "not in the data" cuando la pregunta queda fuera. El autor recomienda activar el modo no-thinking de Qwen3 mediante el sufijo `/no_think` (etiquetas think desactivadas) y usar muestreo con top-k 20, top-p 0,8 y temperatura 0,7.

## Capacidades
- Reescritura en coreano sencillo, en registro 해요체, de datos de ruta y de informes de estación que la aplicación suministra en el contexto.
- Comparación de dos rutas alternativas a partir de los datos incluidos en el prompt.
- Respuesta a preguntas cortas de seguimiento dentro del mismo hilo.
- Abstención ante información ausente: el modelo está entrenado para devolver "not in the data" cuando se le pregunta por salidas, aglomeración, meteorología o cualquier tema ajeno a los datos entregados.
- Ejecución on-device en Android sobre CPU con LiteRT-LM, sin necesidad de servidor.
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes ni razonamiento de múltiples pasos.

## Casos de uso
- Asistente de rutas dentro de la aplicación de metro: la app calcula estaciones, transbordos, distancia y tiempo, y el modelo convierte ese bloque de datos en una explicación en coreano natural para el usuario final.
- Comparación de dos alternativas de trayecto: el usuario pregunta cuál de las dos rutas propuestas conviene; el modelo contrasta los datos de ambas rutas presentes en el prompt y responde en dos o tres frases.
- Aclaración de informes de estación: incidencias, cierres o avisos que el backend envía como texto estructurado se reformulan en lenguaje llano para pasajeros no técnicos.
- Abstención controlada en atención al usuario: ante consultas fuera del ámbito (salidas, aglomeración, clima, preguntas no relacionadas), el modelo responde que no dispone de esos datos, evitando inventar cifras o nombres de estación. Este comportamiento está evaluado en la model card con 0 invenciones de números y 0 invenciones de nombres de estación sobre 40 prompts retenidos.
- Despliegue offline en Android: al compilarse como archivo `.litertlm` y ejecutarse en CPU, el modelo funciona sin conexión, lo que cubre a usuarios en las zonas del metro subterráneo donde no hay cobertura.
- Filtro de datos previo a la respuesta: integrar el modelo como capa de redacción entre el motor de rutas y la interfaz, de modo que cualquier campo ausente en el JSON de entrada se transmita al usuario como "no disponible" en lugar de rellenarse por generación.

## Benchmarks y rendimiento
La model card solo publica una evaluación propia, no un benchmark estándar. Se realizó sobre 40 prompts retenidos, con decodificación greedily y LiteRT-LM 0.21.0 en CPU:

| Metrica | Resultado (int8) |
|---|---|
| Numeros inventados | 0/40 |
| Nombres de estacion inventados | 0/40 |
| Respuesta identica a la referencia | 28/40 (el resto, solo diferencias de redaccion) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamano del archivo `.litertlm`: 622.100.480 bytes (unos 0,62 GB), lo que da una huella de memoria del orden de 0,6 GB para los pesos en int8.
- Tamaño de contexto y consumo de memoria de la caché KV: no disponibles.
- Plataforma objetivo declarada: Android sobre CPU mediante LiteRT-LM. No se mencionan GPU ni aceleradores específicos (NPU o DSP).
- No cabría plantearlo para A100, H100 o RTX 4090: su destino es un dispositivo móvil, y el repositorio no ofrece pesos safetensors ni GGUF para servidores.
- Opciones de despliegue: LiteRT-LM 0.21.0 (versión usada en la evaluación). El autor no publica instructivos para vLLM, llama.cpp, Ollama o TGI, y el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Eval. publicada |
|---|---|---|---|---|---|---|
| nova-metro-qwen3-0.6b-litertlm | 0,6 M (base Qwen3-0.6B) | no disponible | ko | Apache-2.0 | `.litertlm` (int8) | 0 invenciones en 40 prompts retenidos |
| Qwen/Qwen3-0.6B (base) | 0,6 M | no disponible | multilingue (Qwen3) | Apache-2.0 | safetensors y derivados de la comunidad | no disponible en esta ficha |
| Otros modelos on-device en LiteRT-LM | no disponible | no disponible | no disponible | no disponible | `.litertlm` | no disponible |

El único comparable claro es el propio modelo base: `nova-metro` añade el ajuste LoRA de dominio, el registro coreano y el empaquetado `.litertlm`, a cambio de restringirse a la tarea de reescritura de rutas. No se han identificado en la información proporcionada otros modelos de metro cuantizados para LiteRT-LM.

## Limitaciones y advertencias
- Dominio muy estrecho: está diseñado para reescribir datos que la aplicación inserta en el prompt; no debe usarse como modelo generalista de conversación ni como generador de contenido libre.
- Idioma único declarado (coreano). No hay garantías de calidad en castellano, inglés u otras lenguas; el registro objetivo es 해요체.
- Riesgo de alucinación mitigado pero no eliminado: el autor reporta 0/40 invenciones sobre 40 prompts retenidos, cifra pequeña y con decodificación greedy. El uso de int4 debe evitarse explícitamente, ya que produjo errores factuales.
- Debe activarse `/no_think` (etiquetas think desactivadas) para el comportamiento esperado; sin esa instrucción no hay garantía de adherencia a los datos.
- Licencia Apache-2.0, igual que el modelo base (© Qwen team, Alibaba Cloud): permite uso comercial con las obligaciones habituales de atribución y conservación de avisos.
- Repositorio sin señales de adopción (0 descargas, 0 likes) y creado y actualizado el 2026-12-26; conviene verificar el hash sha256 del archivo antes de embeberlo en una aplicación publicada.
- No se especifican tamaño de contexto ni memoria de caché KV, por lo que el dimensionado del dispositivo debe validarse empíricamente.
- No se documenta ninguna validación de seguridad, sesgos o contenido generado fuera del conjunto de evaluación descrito.

## Enlaces
- Hugging Face: https://huggingface.co/novafamilybackup/nova-metro-qwen3-0.6b-litertlm
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Paper, blog o demo adicionales: no disponibles.
