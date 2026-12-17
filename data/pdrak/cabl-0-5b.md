# pdrak/CABL-0.5B

## Resumen

CABL-0.5B es un modelo generativo autorregresivo de texto a CAD y planos de planta de edificios, desarrollado por el usuario pdrak y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre el backbone congelado Qwen/Qwen2.5-0.5B al que se le añaden adaptadores LoRA (r=16, alpha=32) y una cabeza de proyección "severed" de 200 tokens para un DSL de CAD específico. El objetivo es convertir descripciones arquitectónicas en lenguaje natural (número de plantas, forma de la huella, dimensiones, tipo de cubierta, inventario de habitaciones) en representaciones CAD válidas y programas DSL estructurados.

El modelo se entrenó durante 2 épocas (30.778 pasos de optimización) sobre un dataset sintético procedural de 984.896 edificios residenciales, cuantizados a una rejilla de 0,1 m con huellas de 14-18 m × 13-17 m y entre 1 y 3 plantas. La relevancia actual radica en que demuestra que un modelo de 0,5B parámetros con LoRA puede alcanzar una validez CAD prácticamente perfecta (1.0000 en las métricas Tier 4 sobre 10.048 generaciones) en un dominio muy restringido, lo que abre la puerta a pipelines de diseño generativo ligeros y desplegables en hardware modesto.

El checkpoint publicado corresponde a la semilla 10 de una suite de tres semillas (8, 9 y 10), lo que permite evaluar la estabilidad del entrenamiento. El repositorio ocupa 1,0 GB e incluye el cargador personalizado `modeling_qwen_cad.py`, imprescindible para instanciar la cabeza CAD y decodificar el vocabulario DSL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Qwen2.5-0.5B congelado) + adaptadores LoRA (r=16, alpha=32) + cabeza de proyección CAD de 200 tokens |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el prompt se trunca a `MAX_DESCRIPTION_TOKENS`, valor no especificado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

CABL-0.5B parte de un backbone Qwen2.5-0.5B congelado y le superpone adaptadores LoRA de rango 16 y alpha 32, junto con una cabeza de proyección específica de 200 tokens que mapea las representaciones del modelo a un vocabulario DSL de CAD. Esta cabeza "severed" sustituye la proyección original del LM y se decodifica mediante `CADDSLTokenizer`. El entrenamiento se realizó durante 2 épocas, equivalentes a 30.778 pasos de optimización, sobre un dataset sintético procedural de 984.896 edificios residenciales generados con reglas arquitectónicas y cuantizados a una rejilla de 0,1 m, con huellas de 14-18 m × 13-17 m y 1-3 plantas.

No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. La innovación técnica principal es el diseño de la cabeza DSL de 200 tokens y el cargador personalizado `modeling_qwen_cad.py`, que permite decodificar directamente programas CAD válidos a partir de la salida del modelo. El prompt espera dos frases con especificaciones arquitectónicas (plantas, forma de huella, dimensiones o superficie bruta, eje de circulación, tipo de cubierta e inventario de habitaciones) terminadas en punto. El entrenamiento se hizo con descripciones procedurales templadas, sin dropout de atributos ni delimitador explícito de fin de prompt, lo que introduce sensibilidad a la distribución de prompts.

## Capacidades

- Generación autorregresiva de texto a CAD y planos de planta de edificios residenciales en formato DSL.
- Producción de programas DSL estructuralmente válidos con alta fidelidad: Program_IoU de 0,9987 y Exact Program Match de 0,9887 en el checkpoint Seed 10.
- Generación de layouts con múltiples plantas (1-3), formas de huella rectangulares, cubiertas hip y gable, y terrazas exteriores.
- Cumplimiento de reglas arquitectónicas Tier 3 (DAC, RNOR, CFR, CRR, FCP, DPVR, WPVR, VSC) con valores entre 0,9994 y 1,0000.
- Validez CAD Tier 4 (CCR, BVR, WMR, PVR) de 1,0000 sobre 10.048 generaciones.
- Soporte de prompts en inglés con especificaciones de dos frases; no se documenta soporte multilingüe más allá del inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Novedad de layout y DSL exacta frente al conjunto de entrenamiento de 1,0000, lo que indica que el modelo no reproduce memorísticamente los ejemplos de training.

## Casos de uso

- Generación automática de planos de planta residenciales: a partir de una especificación textual de dos frases (plantas, dimensiones, cubierta, habitaciones), el modelo produce un programa DSL decodificable a CAD válido, adecuado para prototipado rápido en estudios de arquitectura.
- Diseño generativo en pipelines de construcción modular: el modelo puede integrarse en un flujo que reciba parámetros de parcela y programa funcional y devuelva layouts con validez CAD Tier 4 de 1,0000, reduciendo la revisión manual inicial.
- Exploración de variantes de layout: con 8.356 prompts únicos evaluados y una tasa de DSL único de 0,9896, el modelo sirve para generar alternativas diversas sobre una misma especificación y comparar Program_IoU y métricas arquitectónicas.
- Validación de reglas arquitectónicas en fase de anteproyecto: las métricas Tier 3 (DAC, RNOR, CFR, CRR, FCP, DPVR, WPVR, VSC) permiten usar el modelo como generador que ya respeta restricciones normativas básicas antes de pasar a un CAD comercial.
- Investigación en text-to-CAD con modelos pequeños: el checkpoint Seed 10, junto con las semillas 8 y 9, permite estudiar la varianza de entrenamiento y la reproducibilidad en un dominio procedural controlado.
- Generación de datasets sintéticos etiquetados: el modelo puede producir pares prompt-DSL válidos para aumentar datos de entrenamiento de otros sistemas de diseño generativo, dado su Exact Program Match de 0,9887.
- Demostraciones educativas de fine-tuning con LoRA sobre Qwen2.5-0.5B: el repositorio incluye el cargador y el tokenizador DSL, lo que facilita reproducir el pipeline en entornos con GPU de gama media.

## Benchmarks y rendimiento

Evaluación sobre `test_final` con N = 10.048 generaciones autorregresivas:

| Metrica | Seed 10 (publicado) | Media 3 semillas ± std |
|---|---|---|
| GVR / PSR / OASR (Tier 1 sintaxis) | 1,000 | 1,000 ± 0,000 |
| ACCstory / ACCroof / DimAR10 | 1,000 | 1,000 ± 0,000 |
| ACCshape | 0,9996 | 0,9999 ± 0,0002 |
| Program_IoU | 0,9987 | 0,9977 ± 0,0008 |
| PEM (Exact Program Match) | 0,9887 | 0,9800 ± 0,0075 |
| Tier 3 reglas arquitectónicas (DAC, RNOR, CFR, CRR, FCP, DPVR, WPVR, VSC) | 0,9994–1,0000 | 0,9998–1,0000 |
| Tier 4 validez CAD (CCR, BVR, WMR, PVR) | 1,0000 (10.048/10.048) | 0,9999 ± 0,0001 |
| ArchProp_JSD (↓) | 0,0040 | 0,0035 ± 0,0004 |
| ArchProp_W1 (↓) | 0,0578 | 0,0542 ± 0,0035 |
| Novedad DSL exacta / layout vs. train | 1,0000 / 1,0000 | 1,0000 ± 0,0000 |
| DSL único (sobre 8.356 prompts únicos) | 0,9896 | 0,9888 ± 0,0013 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; las métricas son específicas del dominio CAD/arquitectónico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El backbone es Qwen2.5-0.5B y el repositorio ocupa 1,0 GB, por lo que la inferencia en fp16/bf16 debería caber holgadamente en GPUs consumer, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del backbone (0,5B) y el uso de LoRA, es razonable esperar que funcione en RTX 3060/4060 o superiores, aunque el autor no lo especifica.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base y del repo (1,0 GB), pero sin confirmación oficial.
- Opciones de despliegue: el autor proporciona un quickstart con `torch`, `transformers`, `peft`, `safetensors` y `huggingface_hub`, cargando `modeling_qwen_cad.py` mediante `importlib`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la cabeza CAD personalizada y el tokenizador DSL probablemente requieren el cargador propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de text-to-CAD con backbone de 0,5B y adaptadores LoRA sobre Qwen2.5. La comparativa con alternativas queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CABL-0.5B (Seed 10) | No disponible (backbone 0,5B + LoRA) | No disponible | Tier 4 CAD 1,0000; PEM 0,9887 | Apache 2.0 | Hugging Face (pdrak/CABL-0.5B) |
| Alternativas text-to-CAD | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio sintético procedural: entrenado exclusivamente con edificios residenciales generados proceduralmente, cuantizados a rejilla de 0,1 m, con huellas de 14-18 m × 13-17 m y 1-3 plantas. No se ha validado en edificios reales ni en tipologías fuera de ese rango.
- Sensibilidad a la distribución de prompts: el fine-tuning LoRA usó descripciones procedurales templadas sin dropout de atributos ni delimitador explícito de fin de prompt. Prompts cortos, sin puntuación o sin inventario de habitaciones pueden fallar en el paso 0 (mitigado con `force_sos=True` en `modeling_qwen_cad.py`) o caer hacia el prior del dataset manteniendo la validez CAD.
- Cargador personalizado obligatorio: es necesario `modeling_qwen_cad.py` (incluido en el repositorio) para instanciar la cabeza CAD de 200 tokens y decodificar el vocabulario DSL; no funciona con un `AutoModelForCausalLM` estándar.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación fuera del dominio; las métricas de validez CAD y reglas arquitectónicas son altas, pero se refieren al dominio sintético de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado.
- Contexto: la longitud máxima de prompt (`MAX_DESCRIPTION_TOKENS`) no está documentada en la información disponible.
- Reproducibilidad: el checkpoint publicado es una sola semilla (Seed 10); las métricas de las semillas 8 y 9 se reportan solo como media y desviación estándar.

## Enlaces

- Hugging Face: https://huggingface.co/pdrak/CABL-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
