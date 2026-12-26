# sautilm/SautiLM-Kuu-STEM

## Resumen

SautiLM-Kuu-STEM es un ajuste fino del modelo Google Gemma 3 1B desarrollado por SautiLM Research en Bunia, Ituri, República Democrática del Congo. Se presenta como un modelo de IA de borde (edge AI) 100 % offline orientado a escenarios de conectividad limitada en el este de África y la RDC, con soporte para frances, ingles y swahili.

El modelo parte de `unsloth/gemma-3-1b-it` y se ha sometido a un ajuste con LoRA (`r=16, alpha=32`, 234 pasos) sobre 1.024 ejemplos verificados de dominio STEM, con lo que se busca un modelo compacto y desplegable en dispositivos Android de gama media con 4 GB o mas de RAM. Se distribuye como bundle LiteRT-LM de 549,58 MB con cuantización INT4 (`dynamic_wi4b32_afp32`), disenado para ejecutarse mediante la librería `litert-lm` en el móvil o tableta.

Su relevancia actual reside en la apuesta por inferencia local en dispositivos con recursos escasos y en la creación de un ecosistema modular (SautiLM-Jua, Nuru, Kuu, Radi) para contextos legales, medicos y educativos en la región. No obstante, el reducido volumen de datos de ajuste (1.024 ejemplos) y los resultados de validación (val loss 1.1022) limitan su robustez frente a modelos gemela de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma 3 1B, `Gemma3ForCausalLM`, 26 capas, `hidden_size=1152`) |
| Parametros totales | 1 000 M (1B, segun modelo base Gemma 3 1B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`cache_length=2048` indicado en la model card) |
| Tipos de cuantizacion | INT4 movil (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | Frances (fr), ingles (en), swahili (sw) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | Safetensors + bundle LiteRT-LM (`.litertlm`, 549,58 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B: un transformer causal de 26 capas con `hidden_size=1152` y ventana de contexto efectiva de 2048 tokens segun la configuración declarada. Sobre esta base, SautiLM aplica un ajuste fino con LoRA (rango `r=16`, `alpha=32`) durante 234 pasos sobre 1.024 ejemplos verificados, con aislamiento estricto de dominio (0 % de contaminación declarada con el dataset de Bbadha).

Los resultados de entrenamiento reportados son una pérdida de entrenamiento de 0.5503 y una mejor pérdida de validación de 1.1022. La verificación en tiempo de ejecución (runtime verification) pasa de 5/10 con el modelo base sin ajuste a 7/10 tras el ajuste fino. La exportación se realiza con `litert-torch` aplicando cuantización `dynamic_wi4b32_afp32` (pesos INT4 con activaciones FP32), lo que reduce el paquete a 549,58 MB, por debajo del presupuesto móvil de 650 MB declarado por el autor. No se menciona RLHF, DPO ni esquemas de decodificación especulativa.

## Capacidades

- Generacion de texto en frances, ingles y swahili.
- Respuestas orientadas a dominio STEM (matematicas, ciencia y tecnología) tras el ajuste LoRA.
- Ejecucion 100 % offline en Android 8.0+ (4 GB RAM recomendados).
- Integracion con un solver determinista externo (`sautilm_sdk.solve_stem_formula_prompt()` y `solve_calc_tags()`) que debe complementar los calculos aritmeticos del modelo.
- Clasificacion y respuesta a prompts educativos de validacion en runtime (7/10 en el conjunto de verificacion declarado).
- Posible uso multilingue combinado fr/en/sw dentro del mismo prompt.
- Soporte para tool calling: no disponible como capacidad nativa declarada en la model card; no se documenta.
- Soporte de agentes multi-paso: no disponible; no se documenta.

## Casos de uso

- Tutoria STEM offline en zonas sin cobertura: el modelo puede responder preguntas basicas de matematicas y ciencias en swahili, francos o ingles desde una APP Android, complementando formulas con `solve_calc_tags()` para evitar errores aritmeticos del modelo 1B.
- Asistente educativo en tabletas escolares de bajo coste: encaja en el presupuesto de memoria de dispositivos con 4 GB RAM y 549,58 MB de paquete, lo que permite su distribucion en aula sin conexión.
- Generacion de ejercicios y explicaciones bilingues swahili/frances: util en escuelas del este de Africa o de la RDC donde la carga curricular alterna ambos idiomas.
- Clasificacion y enrutado previo en pipelines de educacion asistida por voz: puede actuar como capa inicial de respuesta rápida antes de recurrir a modelos mayores en la nube cuando hay conectividad.
- Apoyo a docentes en la redaccion de fichas y resúmenes STEM: admite prompts de tipo summarization y reescritura de conceptos cientificos basicos.
- Prototipado de asistentes locales en investigacion sobre IA de borde: sirve como baseline teseable de 1B con formato LiteRT-LM y cuantizacion INT4 para estudios comparativos en hardware móvil.
- Integracion en aplicaciones de SautiLM como SautiLM-Jua/Kuu para tareas STEM derivadas: el ecosistema modular del autor preve rutar consultas entre tier movil y tier de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no se reportan MMLU, HumanEval, GSM8K ni similares). Los únicos datos de validación internos son la pérdida de entrenamiento (0.5503), la mejor pérdida de validación (1.1022) y la verificacion de runtime (7/10 frente a 5/10 de la base).

| Metrica interna | Base (0 pasos) | SautiLM-Kuu-STEM |
|---|---|---|
| Verificacion de runtime | 5/10 | 7/10 |
| Perdida de entrenamiento | No disponible | 0.5503 |
| Mejor perdida de validacion | No disponible | 1.1022 |

## Requisitos de hardware

- Paquete de modelo: 549,58 MB en cuantización INT4 (`dynamic_wi4b32_afp32`), con un presupuesto objetivo de menos de 650 MB en dispositivo.
- Dispositivo objetivo declarado: movil o tableta Android 8.0+ con al menos 4 GB de RAM.
- GPU de escritorio: no se documentan requisitos especificos; el autor solo indica que la verificacion actual se ha hecho en LiteRT-LM de escritorio y que falta perfilado en un movil Android fisico.
- Cabe en GPU de consumo: si, previsiblemente cualquier GPU con 2-4 GB VRAM podria alojar el modelo de 1B en INT4, aunque no hay mediciones publicadas por el autor.
- Opciones de despliegue: LiteRT-LM como runtime principal (`litert-lm` / `litert-torch` en exportacion). Para el checkpoint safetensors de base son aplicables otras herramientas del ecosistema Gemma (llama.cpp, transformers), pero no estan documentadas en la model card.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Disponibilidad |
|---|---|---|---|---|---|
| SautiLM-Kuu-STEM | 1B | 2048 | Gemma Terms | LiteRT-LM + safetensors | Hugging Face (litert-lm) |
| Gemma 3 1B IT (`google/gemma-3-1b-it`) | 1B | 32K (segun documentacion publica de Gemma 3) | Gemma Terms | safetensors | Hugging Face oficial |
| `unsloth/gemma-3-1b-it` | 1B | 32K | Gemma Terms | safetensors | Hugging Face (base del ajuste) |
| Gemma 2 2B IT | 2B | 8K | Gemma Terms | safetensors | Hugging Face oficial |

El modelo de SautiLM se distingue por la cuantización INT4 empaquetada en LiteRT-LM y por el ajuste fino orientado a STEM en swahili, fr/en. Frente a la base Gemma 3 1B, el contexto anunciado es mucho menor (`cache_length=2048`) y no hay comparativa de benchmarks, por lo que no se puede afirmar superioridad frente al modelo original.

## Limitaciones y advertencias

- El ajuste **no** elimina los errores aritmeticos: la propia model card los reconoce y exige acoplar el solver determinista `sautilm_sdk.solve_stem_formula_prompt()` y `solve_calc_tags()` en produccion.
- Solo 1.024 ejemplos de ajuste y 234 pasos de LoRA (`r=16`): el modelo puede sobreajustar a la distribucion del dataset de entrenamiento y mostrar un comportamiento fragil fuera de dominio.
- Contexto efectivo limitado a ~2048 tokens: no es adecuado para tareas de contexto largo (documentos extensos, multi-turno largo).
- No hay verificacion en dispositivo Android fisico: la validacion de runtime es en LiteRT-LM de escritorio.
- No se han publicado benchmarks estandar comparables (MMLU, GSM8K, HumanEval), lo que impide medir su rendimiento objetivo.
- Riesgo de alucinacion: inherente a un modelo de 1B de tres idiomas con ajuste minimo; usarlo sin verificación factual en dominios sensibles.
- Idiomas limitados a frances, ingles y swahili: no se cubren otros idiomas locales congoleses ni el español.
- Licencia Gemma Terms of Use: impone cláusulas de uso (prohibiciones, atribucion, restricciones de re-distribucion) que conviene revisar antes de integrar en producto comercial.
- Sesgos: no se han evaluado ni documentado auditas de sesgo; la procedencia mixta de idiomas puede generar desbalance de calidad.
- Repo con 10 descargas y 0 likes: ecosistema muy nicho; el soporte y la evolucion del modelo no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/sautilm/SautiLM-Kuu-STEM
- Sitio del autor: https://sautilm.com
- Socio tecnologico: https://www.musantek.com
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
