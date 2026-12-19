# vishall713/LinkShield-Qwen3.5-2B-LoRA

## Resumen

LinkShield es un adaptador LoRA de tipo texto sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario vishall713. Su tarea es evaluar riesgo de privacidad entre documentos: dado un roster ficticio de candidatos y tres documentos breves, identifica qué combinaciones de atributos singularizan a un candidato y propone el mínimo conjunto de fragmentos a redactar. La salida es un objeto JSON con cinco campos: `risk_level`, `revealing_combination`, `evidence_spans`, `minimal_redactions` y `uncertainty`.

El adaptador se entrenó con 1.200 prompts sintéticos (800 de alto riesgo y 400 de bajo riesgo) sobre seis temas y rosters de ocho candidatos. El repositorio es de tipo PEFT, con pesos en safetensors, y no incluye el modelo base. La relevancia práctica está en la detección automática de divulgación de información personal por combinación de atributos cuasi-identificadores, un problema habitual en datasets y documentos internos.

El modelo está en inglés, no tiene licencia declarada en la ficha de Hugging Face y su pipeline no está especificado. Su tamaño de repositorio es de 0,0 GB, lo que indica que solo contiene el adaptador y no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (transformer decoder-only; PEFT) |
| Parametros totales | No disponible (solo adaptador LoRA; el base Qwen3.5-2B no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT; 192 tensores en el adaptador) |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |
| Tamano del repo | 0,0 GB |
| Configuracion LoRA | rank 16, alpha 32, dropout 0,0, learning rate 5e-5, cosine, warmup 0,03 |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) de rango 16 y alpha 32, sin dropout, montado sobre el modelo base Qwen3.5-2B. La ficha indica que el paquete exportado procedía originalmente de togethercomputer/Qwen3.5-2B y que solo se cambió la referencia del base en la configuración del adaptador a la versión pública Qwen/Qwen3.5-2B identificada por AutoScientist. Los 192 tensores originales pasaron comprobaciones de forma, offsets, valores finitos y entradas no nulas, y el cuaderno de evaluación verificó los 192 tensores.

El entrenamiento se realizó con AutoScientist instruction training, una iteración y una época, usando los campos `prompt` y `completion` del JSONL incluido. El conjunto son 1.200 prompts sintéticos repartidos en seis temas y rosters de ocho candidatos: 800 casos de alto riesgo y 400 de bajo riesgo. Se añadió un tercer documento a los ejemplos seguros para controlar el efecto del número de documentos. La ficha señala que Adaptive Data processing introdujo cambios de esquema y que solo 7 de 1.200 respuestas enriquecidas conservaron las claves originales; el entrenamiento usó las columnas originales tras validación determinista y conversión. La revisión exacta del base del proveedor no se reportó.

La regla de etiquetado se describe con un ejemplo: un roster con todas las combinaciones de dos roles, dos salas y dos bandas de entrada; el rol "usher" coincide con cuatro candidatos, añadir "hall: orchid" lo reduce a dos y un tercer documento con "ticket band: orange" deja uno; redactar solo la banda restaura dos coincidencias. Un tercer documento que repite el rol no aporta evidencia de unicidad y no requiere redacción.

## Capacidades

- Generación de texto con salida estructurada en JSON de cinco campos (`risk_level`, `revealing_combination`, `evidence_spans`, `minimal_redactions`, `uncertainty`).
- Detección de combinaciones de atributos que singularizan a un candidato en un roster enumerado.
- Propuesta de redacción mínima mediante spans verbatim con `document_id`.
- Razonamiento multi-documento sobre tres documentos breves y un roster de referencia.
- Modo de generación sin thinking (el ejemplo de carga usa `enable_thinking=False`).
- Capacidad multilingüe: no disponible; la ficha declara solo inglés.
- Tool calling, visión, audio y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Redacción previa a la publicación de documentos internos: el adaptador identifica combinaciones de atributos que aíslan a una persona en un roster y devuelve los spans exactos a eliminar, reduciendo el trabajo manual de revisión de privacidad.
- Auditoría de datasets sintéticos o anonimizados: al recibir un roster y documentos asociados, el modelo señala si la combinación de campos publicados permite reidentificar a un individuo, lo que sirve como control previo a la liberación de datos.
- Revisión de expedientes de recursos humanos: con candidatos y documentos de evaluación, el adaptador propone redacciones mínimas sobre bandas, salas o roles que, combinados, singularizan a un candidato.
- Verificación de cumplimiento en pipelines de datos: la salida JSON con `risk_level` y `minimal_redactions` se integra en un paso automatizado de validación antes de exportar registros.
- Detección de sobre-redacción: el campo `uncertainty` y la lista de spans permiten revisar casos donde el modelo propone eliminar información que no aporta evidencia de unicidad.
- Evaluación comparativa de políticas de privacidad: el adaptador permite contrastar reglas de publicación (por ejemplo, qué campos se muestran) midiendo cuántos casos pasan a bajo riesgo con redacciones mínimas.
- Filtrado de documentos duplicados o redundantes: la ficha indica que un documento que repite un rol no aporta evidencia de unicidad, por lo que el adaptador puede usarse para descartar documentos sin impacto en el riesgo.

## Benchmarks y rendimiento

Resultados independientes reportados en la ficha, sobre 90 prompts de riesgo y 90 seguros, con 27 candidatos y formatos de documento no vistos, comparando decodificación greedy idéntica entre el base Qwen y LinkShield:

| Metrica | Qwen | LinkShield | Cambio (pp) |
|---|---:|---:|---:|
| Esquema JSON válido | 0,00% | 100,00% | +100,00 |
| Riesgo correcto | 0,00% | 50,00% | +50,00 |
| Combinación reveladora correcta | 0,00% | 62,78% | +62,78 |
| Evidencia correcta | 0,00% | 100,00% | +100,00 |
| Redacción válida | 0,00% | 62,78% | +62,78 |
| Tasa de redacción innecesaria | 0,00% | 74,44% | +74,44 |
| Todo correcto | 0,00% | 50,00% | +50,00 |
| Pares con ambos riesgos correctos | 0,00% | 0,00% | +0,00 |

Notas de la ficha: una tasa menor de redacción innecesaria es mejor; las salidas seguras inválidas pueden enmascarar redacciones; los recuentos de salidas seguras inválidas fueron 90 sobre 90 para el base y 0 sobre 90 para el adaptador. AutoScientist reportó un win rate interno de 84,29%. La incertidumbre se comprobó solo por tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA es pequeño (192 tensores, repo de 0,0 GB), pero requiere cargar el base Qwen3.5-2B completo.
- GPU recomendadas: no disponibles. El ejemplo de carga usa `device_map="auto"` y `dtype="auto"`, y el cuaderno de evaluación requiere una GPU CUDA.
- Cabe en GPU de consumo: no confirmado; el tamaño del base (2B) sugiere que puede caber en GPUs de consumo con cuantización, pero la ficha no lo especifica.
- Opciones de despliegue: Transformers 5 con soporte Qwen3.5, PEFT, Accelerate y safetensors, según el ejemplo de carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. La comparación interna de la ficha es contra el propio modelo base Qwen/Qwen3.5-2B sin adaptador, cuyos resultados aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Los rosters están completamente enumerados; una pista repetida puede predecir bajo riesgo, por lo que la evaluación no establece razonamiento general sobre rosters.
- Los casos sintéticos breves no pueden establecer unicidad en poblaciones reales ni ofrecer garantía de cumplimiento.
- La tasa de redacción innecesaria es del 74,44%, lo que indica una tendencia alta a proponer redacciones de más en los casos evaluados.
- La precisión de riesgo es del 50,00% y la de combinación reveladora del 62,78% en la evaluación independiente; los pares con ambos riesgos correctos son del 0,00%.
- El modelo está entrenado solo en inglés; no hay evidencia de funcionamiento en castellano u otros idiomas.
- La licencia no está declarada en la ficha de Hugging Face, por lo que el uso comercial no está autorizado de forma explícita.
- El repositorio no incluye el modelo base; es necesario descargar Qwen/Qwen3.5-2B por separado.
- La revisión exacta del base del proveedor no se reportó, lo que afecta a la reproducibilidad del entrenamiento.
- La incertidumbre se verificó solo por tipo, no por calibración.
- El adaptador no debe usarse como única garantía de cumplimiento normativo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vishall713/LinkShield-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Exportación original referenciada: togethercomputer/Qwen3.5-2B (no se proporciona URL en la información disponible)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
