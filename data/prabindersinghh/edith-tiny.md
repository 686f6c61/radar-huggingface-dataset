# prabindersinghh/EDITH-Tiny

## Resumen

EDITH-Tiny es un modelo de 270 millones de parámetros especializado en function calling para acciones de teléfono, desarrollado por prabindersinghh como un fine-tune completo de Google FunctionGemma 270M. Su propósito es convertir una petición hablada o escrita en una única llamada a función con los argumentos correctos, con un tamaño lo bastante reducido como para ejecutarse en dispositivos móviles y portátiles sin acelerador dedicado.

El modelo mantiene el formato de prompt y de llamada de FunctionGemma, por lo que puede sustituir al modelo base en cualquier pipeline existente sin cambios de integración. Está entrenado específicamente sobre el conjunto Google Mobile Actions, con datos sintéticos de calendario y filas de ToolACE para preservar capacidades generales de uso de herramientas.

Es relevante porque demuestra que un modelo de 270M puede superar a su base en la tarea objetivo (91,8 % frente a 64,4 % sin fine-tune) sin sacrificar rendimiento en function calling general, lo que lo hace adecuado para asistentes de voz locales, auriculares inteligentes y automatización de acciones del sistema operativo. La licencia es Gemma Terms of Use y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text), fine-tune de google/functiongemma-270m-it |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; conversión a MLX mencionada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

EDITH-Tiny es un fine-tune completo (sin LoRA) del modelo FunctionGemma 270M de Google, que emplea la arquitectura gemma3_text, un transformer decoder-only. No se trata de un modelo MoE ni híbrido; todos los parámetros están activos en cada paso de inferencia. El autor no detalla la longitud de contexto nativa del modelo base en la información disponible.

El entrenamiento se realizó en una única GPU H100, con learning rate entre 2e-5 y 3e-5, decaimiento coseno, 3 épocas y batch efectivo de 32. Los datos combinan el split de entrenamiento de Google Mobile Actions con aumentación segura de etiquetas, filas sintéticas de calendario con fechas exactas y 10.000 filas de ToolACE (Apache 2.0) para function calling general. Los pesos publicados son una media uniforme (model soup) de tres ejecuciones, seleccionada de antemano y no por puntuación de evaluación. Ningún ítem de evaluación se usó en entrenamiento. La decodificación recomendada es greedy, igual que en la evaluación.

## Capacidades

- Conversión de peticiones en lenguaje natural a una única llamada a función con argumentos estructurados en formato FunctionGemma.
- Acciones de teléfono: creación de contactos, envío de correo, creación de eventos de calendario, mostrar mapas, abrir ajustes de wifi, encender y apagar linterna.
- Function calling general de un solo turno, con soporte de esquemas de herramientas en formato JSON.
- Integración directa con el formato de prompt y de llamada de FunctionGemma (roles developer y user, etiquetas start_function_call y end_function_call).
- Capacidad de elegir la función correcta con alta precisión (99,9 % de selección correcta de función en Mobile Actions según el autor).
- No soporta visión, audio, ni razonamiento multi-paso ni agentes abiertos.
- Idioma: únicamente inglés.

## Casos de uso

- Asistente de voz en móvil: el modelo traduce una frase como "pon una reunión el miércoles a las 2" en una llamada create_calendar_event con fecha y título correctos, ejecutable localmente sin enviar audio a la nube.
- Auriculares inteligentes: al ejecutarse en el propio dispositivo, permite dictar acciones como enviar un correo o activar la linterna con latencia baja y sin conexión.
- Automatización de ajustes del sistema: mapea peticiones a open_wifi_settings o flashlight on/off, útil para capas de accesibilidad y control por voz.
- Enrutamiento de intenciones en apps: actúa como clasificador y extractor de argumentos para decidir qué función interna invocar antes de llamar a un backend.
- Prototipado de pipelines FunctionGemma: al conservar el formato del base, sirve como reemplazo directo para validar integraciones de tool calling en entornos de desarrollo.
- Filtro previo en asistentes híbridos: resuelve acciones simples en el dispositivo y delega en un modelo mayor (por ejemplo EDITH-Small) las peticiones que requieren razonamiento multi-paso.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente).

| Modelo | Parámetros | Google Mobile Actions (exact match) |
|---|---|---|
| EDITH-Small | 0,6B | 94,2 % |
| EDITH-Tiny | 270M | 91,8 % |
| FunctionGemma, modelo Mobile Actions de Google | 270M | 90,3 % (arXiv 2609.25373) |
| FunctionGemma, cifra publicada por Google | 270M | 85 % |
| FunctionGemma 270M sin fine-tune | 270M | 64,4 % |

| Modelo | BFCL single-turn (media de 13 categorías) |
|---|---|
| EDITH-Tiny | 50,6 % |
| FunctionGemma 270M (base) | 45,7 % |

Desglose por acción en Mobile Actions: create_contact 94,5 %, send_email 97,0 %, create_calendar_event 90,2 %, show_map 76,4 %, open_wifi_settings 97,2 %, flashlight on 92,9 %, flashlight off 100 %. La función correcta se elige el 99,9 % de las veces; la mayoría de los fallos restantes son de redacción de argumentos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB de pesos, más overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna dedicada es necesaria; funciona en RTX 4090, RTX 3060, Apple Silicon (vía MLX tras conversión) y CPU.
- Cabe en GPU consumer y en dispositivos móviles; el autor indica ejecución en teléfonos y portátiles.
- Opciones de despliegue: transformers (referencia), MLX tras conversión; el tag endpoints_compatible sugiere compatibilidad con text-generation-inference. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mobile Actions | BFCL single-turn | Licencia |
|---|---|---|---|---|---|
| EDITH-Tiny | 270M | no disponible | 91,8 % | 50,6 % | Gemma Terms of Use |
| FunctionGemma 270M (base) | 270M | no disponible | 64,4 % sin fine-tune | 45,7 % | Gemma Terms of Use |
| EDITH-Small | 0,6B | no disponible | 94,2 % | no disponible | Gemma Terms of Use |

## Limitaciones y advertencias

- Modelo pequeño: es sólido en acciones de teléfono pero moderado en function calling general (50,6 % en BFCL); para uso de herramientas más amplio el autor recomienda EDITH-Small.
- Alcance limitado a acciones de un solo turno; no está pensado para chat abierto ni para agentes multi-paso.
- Solo inglés; no soporta otros idiomas.
- Riesgo de alucinación en argumentos: aunque la función se elige correctamente el 99,9 % de las veces, los fallos restantes suelen ser de redacción de argumentos, por lo que conviene validar los parámetros generados.
- El autor recomienda emparejarlo con un paso de confirmación para cualquier acción que envíe, borre o modifique datos.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial antes de desplegar en producción.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se dispone de información sobre sesgos específicos ni de longitud de contexto en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabindersinghh/EDITH-Tiny
- EDITH-Small (0,6B): https://huggingface.co/prabindersinghh/EDITH-Small
- Repositorio EDITH (app y scripts de evaluación): https://github.com/prabindersinghh/edith-airpods
- Carpeta de evaluación: https://github.com/prabindersinghh/edith-airpods/tree/main/eval
- Modelo base FunctionGemma 270M: https://huggingface.co/google/functiongemma-270m-it
