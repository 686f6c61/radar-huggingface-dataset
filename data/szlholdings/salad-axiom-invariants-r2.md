# SZLHOLDINGS/salad-axiom-invariants-r2

## Resumen

`salad-axiom-invariants-r2` es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `Qwen/Qwen2.5-Coder-3B-Instruct`. No es un modelo independiente: requiere cargar primero el modelo base de Qwen y aplicar el adaptador mediante `peft.PeftModel`. El repositorio ocupa 0,7 GB e incluye 21 ficheros de pesos y el tokenizador dentro de la subcarpeta `final/`.

Se trata de un artefacto interno del "estate" de SZL Holdings, con cero descargas y cero likes en el momento de la consulta, y la propia model card lo marca como "historical/superseded frontier artifact", es decir, un adaptador histórico reemplazado por una línea posterior. La única verificación operativa documentada es una ejecución en CPU con generación de muestra `verified` (recibo del 2026-12-08).

Dada la ausencia de datos de entrenamiento, benchmarks y evaluación pública, su relevancia práctica es muy limitada fuera del ecosistema interno de SZL Holdings. Se documenta aquí como ficha técnica de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen2.5-Coder-3B-Instruct |
| Parametros totales | No disponible (el adaptador es un subconjunto de bajo rango; el base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | Ingles (`en` segun metadatos) |
| Licencia | `qwen-research` (etiqueta `other` en el repo; enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (PEFT adapter, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de bajo rango (LoRA) acoplado a `Qwen/Qwen2.5-Coder-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros especializado en codigo. La carga se realiza con `PeftModel.from_pretrained` sobre el modelo base en `bfloat16`, y el tokenizador se obtiene tambien del repositorio del adaptador en la subcarpeta `final/`.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, el metodo de ajuste (SFT, RLHF, DPO), el rango del adaptador ni hiperparametros. La model card solo documenta procedencia: carpeta `final/`, modelo base, un escaneo de secretos sin hallazgos (lap108) y una auditoria interna (lap105). No hay innovaciones tecnicas declaradas mas alla del propio ajuste PEFT.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Generacion y asistencia de codigo (capacidad principal del base).
- Razonamiento y matematicas basicas segun las capacidades del base.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`en`).
- Modo thinking, vision o audio: no disponible.
- Capacidad especial verificada: generacion de la cadena `verified` en la prueba de CPU documentada.

## Casos de uso

- Evaluacion interna de adaptadores PEFT: el repositorio sirve como referencia de linaje y trazabilidad dentro del estate de SZL Holdings, con recibos de auditoria y verificacion en CPU.
- Pruebas de carga y despliegue de adaptadores LoRA sobre Qwen2.5-Coder-3B-Instruct: util para validar pipelines de `transformers` + `peft` antes de pasar a adaptadores en produccion.
- Reproduccion de la verificacion documentada: ejecutar el quickstart en CPU para comprobar que el adaptador y el tokenizador se cargan desde la subcarpeta `final/`.
- Canario o control de regresion en pipelines de modelos: al estar marcado como historico/superado, puede emplearse como linea base frente a adaptadores mas recientes.
- Experimentacion academica con adaptadores de bajo rango sobre modelos de codigo de 3B, siempre que se respete la licencia `qwen-research`.
- Archivado y auditoria de artefactos de modelos: el repositorio incluye escaneo de secretos y recibos de auditoria que pueden servir de plantilla para gobernanza de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-Coder-3B-Instruct en `bfloat16` requiere aproximadamente 6-7 GB de VRAM; el adaptador LoRA anade una cantidad marginal (el repo completo ocupa 0,7 GB, pero los pesos activos del adaptador son menores). En cuantizacion de 4 bits el base puede bajar a unos 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en `bfloat16` (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). En cuantizacion 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en `bfloat16`; en GPUs de 6-8 GB con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (verificado en CPU segun la model card); vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, lo cual no esta documentado en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-axiom-invariants-r2 (este) | Adaptador sobre 3B | No disponible | qwen-research | Publico en HF, 0 descargas | Historico/superado, artefacto interno |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3B | No disponible en esta ficha | qwen-research | Publico en HF | Modelo base; ampliamente usado |
| Adaptadores LoRA comunitarios sobre Qwen2.5-Coder-3B | Variable | Heredado del base | Variable | Publicos en HF | Sin auditoria de linaje comparable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo marcado como historico y superado ("historical/superseded frontier artifact"): no se recomienda su uso en produccion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Sin datos de entrenamiento, evaluacion ni benchmarks: riesgo de comportamiento impredecible fuera de la prueba de CPU documentada.
- Riesgo de alucinacion: no evaluado; heredado del modelo base y del ajuste no documentado.
- Idioma: solo ingles segun metadatos; no se garantiza soporte multilingue.
- Licencia `qwen-research`: restringe el uso comercial; es necesario revisar los terminos del modelo base Qwen2.5-Coder-3B-Instruct antes de cualquier despliegue.
- Requiere cargar el modelo base por separado; no es un modelo autonomo.
- La model card contiene referencias a auditorias internas (`SZLHOLDINGS/wave-logs`) no verificables publicamente.
- El adaptador debe cargarse desde la subcarpeta `final/`; ignorar este detalle provoca errores de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-axiom-invariants-r2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
