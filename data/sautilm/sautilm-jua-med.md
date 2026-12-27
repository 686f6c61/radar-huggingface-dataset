# sautilm/SautiLM-Jua-Med

## Resumen
SautiLM-Jua-Med es un modelo de generacion de texto de dominio medico especializado, desarrollado por SautiLM Research en Bunia (Ituri, Republica Democratica del Congo) y publicado bajo el identificador `sautilm/SautiLM-Jua-Med`. Deriva de `unsloth/gemma-3-270m-it` mediante un ajuste fino con LoRA (`r=16`, `alpha=32`) sobre 356 ejemplos verificados de dominio medico, con aislamiento estricto respecto al lexico Bbadha. Forma parte de la arquitectura modular de SautiLM (tier `Jua` de 270M para movil), pensada para inferencia 100 % offline en dispositivos de gama baja.

El artefacto principal es un bundle `sautilm-jua-med.litertlm` de 283,48 MB cuantizado con el esquema `dynamic_wi8_afp32` (pesos INT8, activaciones FP32), orientado a Android 8.0+ (API 26+) con minimo 2 GB de RAM sobre CPU ARM Cortex-A53/A55. Su relevancia radica en el enfoque de IA de borde (edge AI) para entornos con conectividad limitada en Africa Oriental, aunque el propio autor advierte que a 270M parametros el modelo no es fiable en texto libre y debe combinarse con salvaguardas deterministas en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 270M IT (`Gemma3ForCausalLM`), 18 capas, `hidden_size=640` |
| Parametros totales | 270M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048`) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (INT8 en pesos, FP32 en activaciones) |
| Idiomas soportados | fr, en, sw |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | LiteRT-LM (`sautilm-jua-med.litertlm`), repo safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer causal derivado de Google Gemma 3 270M IT: 18 capas, `hidden_size=640` y una ventana de contexto de 2048 tokens. El ajuste se realizo con LoRA (`r=16`, `alpha=32`) durante 114 pasos sobre 356 ejemplos verificados con aislamiento estricto de dominio (0 % de filtracion del lexico Bbadha). Las metricas reportadas son una perdida de entrenamiento de 2,4791 y una mejor perdida de validacion de 3,1052. La exportacion se hizo con `litert-torch` aplicando la cuantizacion movil `dynamic_wi8_afp32`.

No se documenta el uso de RLHF ni DPO en la informacion disponible. El modelo se disena como pieza de un ecosistema mayor (tiers `Nuru` de vision en TFLite, `Kuu` de 1B/4B y un futuro tier `Radi` de baja latencia) y se complementa en produccion con componentes deterministas como `BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard` y `LegalCitationVerifier`.

## Capacidades
- Generacion de texto en frances, ingles y suajili, orientada al dominio medico.
- Ejecucion 100 % offline sobre dispositivos Android de gama baja.
- Inferencia en CPU ARM (Cortex-A53/A55) con consumo minimo de memoria (bundle de 283,48 MB).
- Integracion en el SDK `com.musantek.sautilm` como componente de un pipeline con guardas deterministas.
- No se documentan capacidades de tool calling, function calling, vision, audio ni razonamiento multi-paso en la informacion disponible.
- Verificacion de runtime reportada: 4/8 en el conjunto de prueba; la base de 0 pasos obtiene 3/8 y la version seleccionada 6/8.

## Casos de uso
- Triage medico basico offline en zonas sin conectividad: el modelo puede generar respuestas iniciales en suajili o frances, siempre filtradas por `ClinicalMobileGuard` para bloquear recomendaciones de dosis pediatrica o diagnosticos no fundamentados.
- Asistente de consulta en centros de salud rurales: uso como capa de lenguaje en una aplicacion Android que combina la generacion del modelo con un motor lexico determinista (`BbadhaDeterministicLexiconEngine`) para consultas de terminologia medica.
- Traduccion de orientaciones sanitarias entre frances, ingles y suajili: aprovechando los tres idiomas soportados en contextos de comunicacion con pacientes.
- Clasificacion y enrutado de consultas medicas dentro de un sistema mayor: el tier `Jua` sirve como capa rapida antes de escalar al tier `Kuu` de 1B o 4B.
- Formacion sanitaria comunitaria: generacion de explicaciones simplificadas sobre higiene, prevencion o sintomas basicos, con revision humana obligatoria.
- Prototipos academicos de IA de borde para investigacion en modelos pequenos en contextos de bajos recursos, con 2 GB de RAM como minimo en Android 8.0+.
- Pruebas de integracion con LiteRT-LM en pipelines moviles: validar el bundle `.litertlm` y su despliegue con `litert-torch`.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| `domain_eval_v2` (peso parametrico bruto) | 15,0 % semantico |
| `bbadha_eval_v1` (peso parametrico bruto) | 5,56 % (47,78 % con RAG hibrido) |
| `BbadhaDeterministicLexiconEngine` (guardia determinista) | 81,11 % de precision semantica sin hardcoding |
| Verificacion de runtime | 4/8 (base 0 pasos: 3/8; seleccionado: 6/8) |
| Perdida de entrenamiento | 2,4791 |
| Mejor perdida de validacion | 3,1052 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: minimo 2 GB de RAM en dispositivo movil; bundle de 283,48 MB en formato INT8.
- GPU recomendadas: no aplica; el diseno apunta a CPU ARM Cortex-A53/A55 en Android 8.0+ (API 26+).
- Compatibilidad con GPU de consumo: no documentada; el objetivo es edge computing en movil.
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`), exportado con `litert-torch`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tier `Radi` planeado apunta a menos de 50 ms, pero no corresponde a este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| SautiLM-Jua-Med | 270M | 2048 | Gemma Terms | LiteRT-LM INT8 | Fine-tune medico de Gemma 3 270M IT |
| Gemma 3 270M IT | 270M | 2048 | Gemma Terms | safetensors, GGUF | Base de SautiLM-Jua-Med |
| SautiLM-Kuu-Med | 1B (movil) / 4B (PC) | no disponible | Gemma Terms (presumible) | GGUF | Tier superior del mismo ecosistema, en pre-piloto |

## Limitaciones y advertencias
- A 270M parametros, el peso parametrico bruto rinde mal: 15,0 % en `domain_eval_v2` y 5,56 % en `bbadha_eval_v1`. En produccion debe ir siempre acompanado de guardas deterministas (`BbadhaDeterministicLexiconEngine`, `ClinicalMobileGuard`, `LegalCitationVerifier`).
- Prohibicion expresa de uso para dosificacion pediatrica en texto libre, citas legales sin fundamento y recuperacion lexica sin apoyo (perdida de 81,11 % si se usa el motor determinista en lugar del modelo).
- Alta probabilidad de alucinacion en consultas fuera del dominio de entrenamiento (356 ejemplos).
- Contexto limitado a 2048 tokens: no apto para documentos extensos o conversaciones muy largas.
- Licencia Gemma Terms of Use: restricciones de uso comercial sujetas a los terminos de Google.
- Entrenado con 356 ejemplos y 114 pasos: cobertura limitada de casos medicos y baja generalizacion.
- El repositorio tiene 21 descargas y 0 likes, lo que indica poca validacion externa; verificar el bundle antes de desplegar.
- No se documentan benchmarks estandar; la evaluacion oficial no es reproducible publicamente.

## Enlaces
- Hugging Face: https://huggingface.co/sautilm/SautiLM-Jua-Med
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Sitio de SautiLM: https://sautilm.com
- Socio tecnico MusanTek: https://www.musantek.com
