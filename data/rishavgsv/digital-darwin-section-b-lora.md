# rishavgsv/digital-darwin-section-b-lora

## Resumen

Digital Darwin Section B es un adaptador LoRA desarrollado por Rishav Kumar (identificado en la model card como alumno con matrícula 23AI043) sobre el modelo base Qwen/Qwen3-0.6B. Su función es muy concreta: extraer seis campos estructurados de ofertas de empleo indias escritas en inglés, hindi o hinglish (mezcla de ambos), devolviendo un objeto JSON con la categoría del puesto, la modalidad de trabajo, el empleador, la ciudad, la experiencia mínima en años y el salario anual máximo en lakh rupees. Los valores ausentes o no especificados se representan como `null`.

El adaptador se enmarca en un ejercicio académico de ajuste fino con PEFT y no es un modelo de propósito general. El modelo base Qwen3-0.6B es un transformer denso de aproximadamente 0,6 mil millones de parámetros con soporte multilingüe, sobre el que se aplica una capa LoRA de rango 16 entrenada durante una sola época (94 pasos de optimización) en FP16 sobre una GPU Tesla T4.

La relevancia de esta ficha es acotada: se trata de un artefacto de demostración con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y evaluado únicamente sobre un conjunto de test sintético. Sirve como ejemplo de pipeline de extracción de información con modelos pequeños y adaptadores ligeros, pero no debe considerarse un componente listo para producción sin una validación adicional sobre datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-0.6B |
| Parametros totales | No disponible para el adaptador; el base Qwen3-0.6B ronda los 0,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-0.6B, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en FP16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en), hindi (hi) y hinglish (mezcla) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha / dropout | 16 / 32 / 0,05 |
| Revision del modelo base | c1899de289a04d12100db370d81485cdf75e47ca |
| Libreria | peft |
| Tamano del repositorio | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT sobre Qwen/Qwen3-0.6B, un transformer denso de la familia Qwen3. La model card no detalla la arquitectura interna del base (número de capas, dimensión oculta, mecanismo de atención), por lo que esa información debe consultarse en la ficha del modelo base. El adaptador LoRA emplea rango 16, alpha 32 y dropout 0,05, lo que constituye una configuración estándar de ajuste ligero.

El entrenamiento consistió en una única época con 94 pasos de optimización, en precisión FP16 y sobre una GPU Tesla T4. El conjunto de datos se dividió en 1.500 ejemplos de entrenamiento, 200 de validación y 200 de test reservado. Los datos son sintéticos y cubren inglés, hindi y hinglish. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la mención a las tres variantes lingüísticas. La tarea se formula como extracción de información estructurada con salida JSON estricta y decodificación determinista.

## Capacidades

- Extracción de seis campos estructurados de ofertas de empleo: categoría del puesto, modalidad de trabajo, empleador, ciudad, experiencia mínima en años y salario anual máximo en lakh rupees.
- Generación de salida JSON con representación explícita de valores ausentes mediante `null`.
- Procesamiento de texto en inglés, hindi y hinglish.
- Manejo de prompts en formato chat (la model card menciona el uso de un chat prompt común para base y adaptador).
- Generación de texto genérica heredada del modelo base Qwen3-0.6B (no es el foco del adaptador).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito para este adaptador.

## Casos de uso

- Extracción estructurada de ofertas de empleo en portales indios: el adaptador convierte un anuncio en texto libre a un JSON con los seis campos definidos, lo que facilita la indexación y el filtrado en bases de datos de empleo. Es adecuado por su formato de salida estricto y su entrenamiento específico en hinglish.
- Normalización de datos para agregadores de ofertas laborales: permite homogeneizar campos como ciudad o modalidad de trabajo a partir de fuentes heterogéneas antes de cargarlos en un pipeline de analítica.
- Enriquecimiento de datasets de investigación sobre el mercado laboral indio: al devolver `null` en campos ausentes, facilita distinguir entre información no presente y valores inferidos, lo que ayuda a mantener la trazabilidad.
- Prototipado rápido de pipelines de información con modelos pequeños: al ser un adaptador LoRA sobre un modelo de 0,6 mil millones de parámetros, puede desplegarse en hardware modesto para pruebas de concepto de extracción de entidades.
- Filtrado y clasificación previa en sistemas de recomendación de empleo: la salida estructurada permite aplicar reglas de negocio (por ejemplo, filtrar por salario mínimo o modalidad) sin necesidad de un LLM de mayor tamaño.
- Demostración educativa de ajuste fino con PEFT: sirve como ejemplo reproducible de entrenamiento LoRA con evaluación sobre un split congelado, útil en cursos o talleres sobre extracción de información.
- Extracción de campos en conversaciones o mensajes de reclutamiento en hinglish: aunque no está validado en ese dominio, el formato de salida y el soporte lingüístico lo hacen candidato para pruebas controladas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test sintético congelado (200 ejemplos), comparando el modelo base con el adaptador:

| Metrica | Modelo base | Modelo con adaptador LoRA |
|---|---:|---:|
| JSON valido | 11,50% | 100,00% |
| F1 micro por campo | 13,31% | 99,86% |
| Exact match en los seis campos | 0,00% | 99,00% |

Estos resultados corresponden exclusivamente al conjunto de test sintético. La model card indica explícitamente que el rendimiento sobre ofertas de empleo reales no ha sido establecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo base de aproximadamente 0,6 mil millones de parámetros, la inferencia en FP16 requiere del orden de 1,2-1,5 GB solo para los pesos del base, más el overhead del runtime.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4, lo que sugiere que la inferencia es viable en GPUs de gama media y en muchas GPUs de consumo.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 4-6 GB de VRAM, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la model card indica el uso del CLI `predict.py` del directorio `section_b` con dependencias fijadas y la variable `HF_REPO`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Digital Darwin Section B (este adaptador) | Adaptador LoRA sobre Qwen3-0.6B (~0,6 mil millones) | No disponible | Extracción de campos de ofertas de empleo en hinglish | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base) | ~0,6 mil millones | No disponible en esta ficha | Modelo generativo multilingüe de propósito general | No disponible en esta ficha | Hugging Face |
| Alternativas de extracción de información con modelos pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA para extracción de información en hinglish) en la documentación proporcionada.

## Limitaciones y advertencias

- Evaluación exclusivamente sobre datos sintéticos: la model card advierte que el rendimiento en ofertas de empleo reales no ha sido establecido.
- Ambigüedad en los datos de entrada: la propia model card señala que la redacción de salarios y experiencia, los nombres de empresas y la distinción entre ubicación del puesto y oficinas de la empresa pueden ser ambiguos.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso para uso en producción sin consultar al autor.
- Modelo base de tamaño reducido: Qwen3-0.6B tiene una capacidad limitada para tareas fuera del dominio de entrenamiento, lo que restringe su generalización.
- Riesgo de alucinación: aunque el adaptador produce JSON válido en el test sintético, no hay garantía de que los valores extraídos sean correctos en entradas fuera de distribución.
- Cobertura lingüística limitada a inglés, hindi y hinglish; no se documenta soporte para otras lenguas.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad.
- Artefacto académico: cero descargas y cero likes en el momento de la consulta, sin mantenimiento documentado ni versionado más allá de la revisión del base registrada en `adapter_config.json`.
- Dependencia de un CLI específico (`predict.py`) con dependencias fijadas; no se documentan otras vías de integración.

## Enlaces

- Hugging Face: https://huggingface.co/rishavgsv/digital-darwin-section-b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de PEFT: https://github.com/huggingface/peft
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
