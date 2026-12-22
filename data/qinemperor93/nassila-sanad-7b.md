# QinEmPeRoR93/nassila-sanad-7b

## Resumen

Nassila Sanad 7B es un modelo de lenguaje causal especializado en *grounding* académico de texto completo, desarrollado por el usuario QinEmPeRoR93 y afinado sobre el modelo base inception42/Jais-3-7B (arquitectura k2-horizon, licencia Apache-2.0). Su función es concreta: dado un fragmento de manuscrito y extractos literales de las fuentes citadas, descompone el pasaje en afirmaciones atómicas, extrae citas textuales que las respaldan o contradicen, genera una justificación semántica de una frase y emite veredictos calibrados en JSON estricto bajo el contrato `sanad-grounding-v1`.

El modelo está pensado como pieza final de verificación antes del envío de un manuscrito, ejecutándose de forma local para evitar subir borradores no publicados a APIs en la nube. Es bilingüe inglés-arábico con paridad declarada entre ambos idiomas, y se distribuye en formato GGUF para llama.cpp (a partir de la versión b13432 / v1.2.0). Los veredictos finales del pasaje los calcula código determinista externo (`grounding-llm.ts`), no el modelo.

Con 9.0B parámetros totales (8.999.178.240), la versión cuantizada Q6_K ocupa 6,89 GiB y la Q5_K_M 6,02 GiB, lo que permite ejecutarlo en portátiles con 8 GB de VRAM. El autor reporta que supera a generalistas open-weight de hasta 4,5 veces más tamaño en *grounding* árabe a ciegas y que cierra las etiquetas think en el primer token, sin sobrecoste de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model basado en `K2HorizonForCausalLM` (k2-horizon) de inception42/Jais-3-7B |
| Parametros totales | 8.999.178.240 (9,0B, tier 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `max_seq_length=2560`) |
| Tipos de cuantizacion | GGUF: Q6_K (6,89 GiB), Q5_K_M (6,02 GiB), Q8_0 (usado en benchmarks); Safetensors bfloat16 en el repo `nassila-sanad-7b-unquant` |
| Idiomas soportados | Inglés (`en`) y árabe (`ar`) únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio principal) y Safetensors bfloat16 (repo unquant) |

## Arquitectura y entrenamiento

El modelo parte de inception42/Jais-3-7B, un transformer causal de la familia k2-horizon con 9,0B parámetros. El ajuste fino corresponde a la etapa FT-7L (v131): QLoRA nativo en bfloat16 fusionado mediante `PeftModel.merge_and_unload(safe_merge=True)`. El conjunto de entrenamiento consta de 2.606 filas bilingües adjudicadas por el propietario (1.719 en inglés y 887 en árabe), verificadas contra scripts de control de contaminación y de puertas de entrenamiento en árabe, con 0 colisiones léxicas detectadas.

La función de pérdida se aplica solo sobre las respuestas del asistente (`--assistant-only-loss`) con descarte en desbordamiento (`--on-overflow drop`) y longitud máxima de secuencia de 2.560 tokens, de modo que no se truncan respuestas JSON por la derecha. El contrato de salida `sanad-grounding-v1` incluye `claims[]` atómicos, `hasNumericClaim`, `sourceQuotes[]` literales, `rationale[]` de una frase, `verdict`, `overallVerdict` y `overallRationale[]`. Una innovación destacada es que el modelo está afinado para cerrar las etiquetas think en el primer token, con 0 tokens de razonamiento y una tasa de parseo JSON estricto de 1.000.

## Capacidades

- Descomposición de pasajes académicos en afirmaciones factuales atómicas.
- Extracción de citas textuales de respaldo o contradicción a partir de extractos de fuentes.
- Generación de justificaciones semánticas de una frase por afirmación.
- Asignación de veredictos calibrados por afirmación y veredicto global del pasaje.
- Salida en JSON estricto bajo el contrato `sanad-grounding-v1`, sin tokens de razonamiento.
- Procesamiento bilingüe inglés y árabe con paridad declarada, incluida normalización de dígitos arábigo-índicos (٠–٩ / ۰–۹) en las guardas numéricas del código verificador.
- Detección de contradicciones numéricas entre afirmación y fuente.
- Modo conversacional declarado en los metadatos del Hub.
- No dispone de visión, audio ni tool calling según la información disponible.

## Casos de uso

- Verificación pre-envío de manuscritos académicos: el modelo recibe un pasaje y los extractos literales de las fuentes citadas y devuelve veredictos por afirmación en JSON, de modo que el autor puede revisar cada cita antes de enviar el artículo sin subir borradores no publicados a servicios en la nube.
- Control de integridad de citas en revisión por pares: un editor o revisor puede pasar cada párrafo del manuscrito junto con los PDF de referencia para localizar afirmaciones no respaldadas o contradichas, con citas textuales verificables por código determinista.
- Auditoría de tesis doctorales en árabe e inglés: la paridad bilingüe y la normalización de dígitos arábigo-índicos permiten comprobar afirmaciones numéricas y citas en manuscritos escritos en cualquiera de los dos idiomas con el mismo contrato de salida.
- Integración en pipelines de revisión editorial: al emitir JSON estricto con tasa de parseo 1.000 y latencia mediana de 2,32 s en RTX 6000 Ada, el modelo puede encadenarse a un verificador determinista (`grounding-llm.ts`) que comprueba cada subcadena de cita y rechaza promociones a `pass` de salidas no parseadas.
- Despliegue local en portátiles de investigación: las cuantizaciones Q5_K_M (6,02 GiB) y Q6_K (6,89 GiB) caben en equipos con 8 GB de VRAM, lo que permite ejecutar la verificación completa offline en el propio ordenador del investigador.
- Detección de contradicciones numéricas en informes técnicos: el campo `hasNumericClaim` y las guardas numéricas permiten señalar cifras que no coinciden con la fuente citada, útil en informes con datos experimentales.
- Evaluación comparativa de modelos de grounding: el contrato `sanad-grounding-v1` y los scripts de evaluación publicados permiten reproducir los benchmarks del autor frente a modelos generalistas en el mismo hardware y precisión.

## Benchmarks y rendimiento

Resultados declarados por el autor con GGUF Q8_0, `llama-server --jinja` v1.2.0, `temperature=0.2`, `seed=42`, prompt de producción y evaluadores idénticos (`guards=False`):

| Metrica | Resultado |
|---|---|
| Precisión de veredictos por afirmación (árabe, 3 semillas) | 90,7% |
| Estado de pasaje (árabe) | 92,3% |
| Citas textuales (árabe) | 100,0% |
| Falsos positivos de respaldo (árabe) | 0 / 597 |
| Docling Clean (inglés) | 99,5% |
| EN v3 Gate (inglés) | 97,9% |
| EN Compound (inglés) | 95,7% |
| Parseo JSON estricto | 1.000 |
| Tokens de razonamiento | 0 |
| Latencia mediana (RTX 6000 Ada) | 2,32 s (~150 tok/fila) |

Comparación en grounding árabe a ciegas frente a modelos base y generalistas (misma precisión Q8_0):

| Modelo | Diferencia frente a Sanad 7B | Tasa de falsos soportes |
|---|---|---|
| Jais-3-7B (stock) | -12,4 pp | 22x-99x mayor |
| Jais-3-32B | -17,8 pp | 22x-99x mayor |
| Qwen3.5-9B | -22,7 pp | 22x-99x mayor |
| Gemma-4-12B-it | -22,8 pp | 22x-99x mayor |
| Fanar-2-27B | -30,2 pp | 22x-99x mayor |
| Fanar-1-9B | -42,2 pp | 22x-99x mayor |

El autor indica además que Sanad 7B es 4,3 veces más rápido que Jais-3-32B stock y que no requiere plantilla de chat personalizada. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,02 GiB para Q5_K_M, 6,89 GiB para Q6_K y aproximadamente 9,5 GiB para Q8_0 (pesos más overhead de contexto).
- GPU recomendadas: RTX 6000 Ada para la latencia medida (2,32 s mediana); cualquier GPU con 8 GB o más de VRAM para Q5_K_M y Q6_K.
- Compatibilidad con GPU de consumo: sí, en portátiles y tarjetas con 8 GB de VRAM usando Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp (mainline >= b13432 / v1.2.0) mediante `llama-server --jinja`; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: 2,32 s de latencia mediana y ~150 tokens por fila en RTX 6000 Ada con Q8_0; 4,3 veces más rápido que Jais-3-32B stock según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en grounding árabe | Licencia | Formato |
|---|---|---|---|---|---|
| Nassila Sanad 7B | 9,0B | no disponible | Referencia (90,7% veredictos) | Apache-2.0 | GGUF, Safetensors |
| Jais-3-7B (stock) | ~9,0B | no disponible | -12,4 pp | Apache-2.0 | Safetensors, GGUF |
| Jais-3-32B | 32B | no disponible | -17,8 pp | no disponible | no disponible |
| Qwen3.5-9B | 9B | no disponible | -22,7 pp | no disponible | no disponible |
| Gemma-4-12B-it | 12B | no disponible | -22,8 pp | no disponible | no disponible |
| Fanar-2-27B | 27B | no disponible | -30,2 pp | no disponible | no disponible |
| Fanar-1-9B | 9B | no disponible | -42,2 pp | no disponible | no disponible |

Los modelos comparados son generalistas evaluados bajo el mismo contrato `sanad-grounding-v1` y a la misma precisión Q8_0; las diferencias se miden en puntos porcentuales de precisión en grounding árabe a ciegas.

## Limitaciones y advertencias

- Solo soporta inglés y árabe; otros idiomas no están cubiertos.
- Es un modelo especializado en grounding académico: su uso fuera del contrato `sanad-grounding-v1` no está validado y los benchmarks presentados solo cubren esa tarea.
- Los veredictos finales del pasaje deben calcularse con código determinista externo; el modelo no debe promoverse a `pass` sin verificar las subcadenas de cita.
- Riesgo de alucinación en citas textuales fuera del dominio de entrenamiento: aunque el autor reporta 100% de citas literales en árabe, el conjunto de entrenamiento es pequeño (2.606 filas).
- La longitud de contexto no está publicada; el entrenamiento usó secuencias de hasta 2.560 tokens, por lo que pasajes y extractos más largos pueden degradar la calidad.
- Los resultados de benchmarks son autoinformados por el autor y no se han verificado de forma independiente; no hay resultados en benchmarks generales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 likes y 4.014 descargas en el momento de la consulta; el autor mantiene otros repositorios relacionados (nassila-sanad-9b retirado y nassila-sanad-7b-unquant).

## Enlaces

- Hugging Face: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Versión sin cuantizar: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b-unquant
- Modelo retirado: https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Repositorio Nassila: https://github.com/gsakkaf93/Nassila
- Documentación Nassila: https://nassila-web.vercel.app/
