# sautilm/SautiLM-Jua-STEM

## Resumen

SautiLM-Jua-STEM es un modelo de generación de texto de 270 millones de parámetros desarrollado por SautiLM Research (Bunia, Ituri, República Democrática del Congo) y afinado a partir de `unsloth/gemma-3-270m-it`. Forma parte de la arquitectura multinivel de SautiLM, en la que la familia Jua constituye el estándar móvil de 270M, pensada para ejecutarse íntegramente en dispositivos Android de gama baja sin conexión a internet.

El modelo está especializado en dominios STEM y orientado a casos de uso de África Oriental y la RDC, con soporte declarado para francés, inglés y suajili. Se distribuye como paquete LiteRT-LM cuantizado en INT8 (`dynamic_wi8_afp32`) de 283,48 MB, verificado para Android 8.0+ con al menos 2 GB de RAM y CPU ARM Cortex-A53/A55.

Su relevancia radica en el enfoque de inferencia offline en el borde (edge AI) para entornos con conectividad limitada. El propio autor advierte de que, por su tamaño, el modelo debe utilizarse siempre acompañado de guardas deterministas en producción: no es apto para recall libre de dosis pediátricas, citas legales sin fundamento ni recuperación de diccionario sin apoyo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Google Gemma 3 270M IT (Gemma3ForCausalLM), 18 capas, hidden_size=640 |
| Parámetros totales | 270 millones (tamaño de la familia; el paquete LiteRT ocupa 283,48 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (cache_length=2048) |
| Tipos de cuantización | INT8 dinámico (`dynamic_wi8_afp32`) |
| Idiomas soportados | Francés, inglés y suajili |
| Licencia | Gemma Terms of Use |
| Formato de pesos | Paquete LiteRT-LM (`sautilm-jua-stem.litertlm`); el repositorio incluye safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Gemma 3 en su variante de 270M parámetros (instrucción-tuning), con 18 capas y dimensión oculta de 640. El ajuste se realizó con LoRA de rango 16 y alpha 32 durante 234 pasos sobre 1.024 ejemplos verificados, con aislamiento estricto de dominio declarado (0 % de fuga de Bbadha). Las métricas de entrenamiento son de pérdida 0,6713 en entrenamiento y 1,6432 en la mejor validación.

La exportación se hizo mediante `litert-torch` con cuantización móvil INT8 `dynamic_wi8_afp32`. La verificación de runtime declarada es de 4/10 en la versión final, con base de 0 pasos en 5/10 y modelo seleccionado en 6/10, lo que indica un ajuste modesto sobre la línea base. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en francés, inglés y suajili.
- Enfoque en contenido STEM (ciencia, tecnología, ingeniería y matemáticas).
- Ejecución íntegramente offline en Android mediante LiteRT-LM.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Tutoring STEM offline en zonas rurales: el modelo puede resolver dudas básicas de matemáticas y ciencias en francés y suajili sin conexión, ejecutándose en teléfonos Android con 2 GB de RAM.
- Aplicaciones educativas embebidas: integración en el SDK `com.musantek.sautilm` para asistencia en el aula en contextos de baja conectividad.
- Clasificación y enrutado de consultas: primer nivel de un pipeline multinivel que deriva peticiones complejas a los modelos SautiLM-Kuu (1B/4B).
- Asistencia a la toma de decisiones agronómicas: respuestas guiadas con el modelo Nuru de visión para diagnóstico de cultivos en el ecosistema Juamea.
- Apoyo a personal sanitario en contextos sin red: el modelo se usa como componente de un sistema con `ClinicalMobileGuard` y `BbadhaDeterministicLexiconEngine`; no debe usarse en recall libre de dosis pediátricas.
- Soporte legal de primer nivel en RDC: integrado con `LegalCitationVerifier` para búsqueda en la familia Jua-Ius (ley DRC/OHADA); no genera citas sin verificación.
- Telemetría y asistencia en campo: respuesta a consultas técnicas en suajili/francés en dispositivos de bajo consumo.

## Benchmarks y rendimiento

Los datos proporcionados incluyen evaluaciones internas, no benchmarks públicos estándar como MMLU o HumanEval:

| Evaluación | Resultado |
|---|---|
| `domain_eval_v2` (semántica, pesos paramétricos) | 15,0 % |
| `bbadha_eval_v1` (hibrido RAG) | 5,56 % (47,78 % híbrido) |
| `bbadha_eval_v1` con `BbadhaDeterministicLexiconEngine` | 81,11 % (motor determinista, sin hardcoding) |
| Verificación de runtime | 4/10 (base 0-step 5/10; seleccionado 6/10) |
| Pérdida train / val | 0,6713 / 1,6432 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo objetivo: Android 8.0+ (API 26+), ARM Cortex-A53/A55, mínimo 2 GB de RAM.
- Paquete LiteRT-LM de 283,48 MB; no requiere GPU dedicada.
- No aplica a GPU de datacenter (A100, H100) en el formato publicado.
- Opciones de despliegue: LiteRT-LM (formato nativo); no se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el modelo hermano previsto SautiLM-Radi aspira a < 50 ms, pero no en esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SautiLM-Jua-STEM | 270M | 2048 | Gemma Terms of Use | LiteRT-LM, safetensors |
| Gemma 3 270M IT (base) | 270M | 2048 | Gemma Terms of Use | Hugging Face, various runtimes |
| SautiLM-Jua-Lex | 270M | 2048 | Gemma Terms of Use | LiteRT-LM (ecosistema SautiLM) |
| SautiLM-Jua-Med | 270M | 2048 | Gemma Terms of Use | LiteRT-LM (ecosistema SautiLM) |

No hay resultados de benchmarks comparables publicados para contrastar el rendimiento frente a la línea base.

## Limitaciones y advertencias

- Riesgo elevado de alucinación en recuperación libre: 15,0 % semántico en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1`.
- Obligatorio el uso de guardas deterministas en producción (política `sautilm_sdk.MODEL_TIER_POLICY`), en particular `BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard` y `LegalCitationVerifier`.
- Prohibido en producción el cálculo de dosis pediátricas, las citas legales sin fundamento y el recall de diccionario sin apoyo.
- Contexto limitado a 2048 tokens; los documentos largos requieren recuperación y troceado.
- Idiomas limitados a francés, inglés y suajili; no se documenta cobertura adicional.
- Ajuste LoRA con solo 1.024 ejemplos y 234 pasos, con mejora de runtime de 5 a 6 sobre 10 (base 0-step); la ganancia sobre la línea base es modesta.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribución; hay que revisar los términos antes de integrar en productos.
- Repositorio con 16 descargas y 0 likes en el momento de la consulta; ecosistema y documentación en fase temprana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-STEM
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio de SautiLM: https://sautilm.com
- Socio técnico MusanTek: https://www.musantek.com
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it
