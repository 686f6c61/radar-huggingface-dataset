# Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f13

## Resumen

Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f13 es una cuantizacion de precision mixta int4 del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollada por el usuario Raasa. El modelo base es un transformer decoder-only de Qwen (Alibaba) especializado en generacion de codigo, afinado con instrucciones. Esta version concreta aplica una receta de cuantizacion int4mix combinada con kernels TinyGEMM y un ajuste fino orientado a TPOT (time per output token), segun se deduce del sufijo del identificador.

El interes de esta ficha es doble: por un lado documenta una tecnica de compresion (precision mixta int4) sobre un modelo de codigo pequeno; por otro, ilustra un caso de cuantizacion experimental publicada por un tercero, no por el equipo original de Qwen, con acceso restringido y sin datos de evaluacion publicados. El numero de parametros reportado en los safetensors (961.250.816) difiere del nominal del nombre comercial (1.5B), algo habitual en artefactos cuantizados donde solo se materializan los tensores empaquetados.

Se trata de un modelo orientado a inferencia eficiente en entornos con VRAM limitada, no de un modelo de proposito general de gran escala. Su utilidad practica depende de validar que la cuantizacion no degrade en exceso la calidad de generacion de codigo respecto al modelo base en fp16/bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion int4 de precision mixta con kernels TinyGEMM |
| Parametros totales | 961.250.816 (segun safetensors del artefacto cuantizado); modelo base nominal 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta contexto largo, pero no se confirma para este artefacto) |
| Tipos de cuantizacion | int4 mixto (int4mix); tag secundario "8-bit"; pesos empaquetados con TinyGEMM |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-1.5B-Instruct es un transformer decoder-only de la familia Qwen2, con atencion causal estandar, RoPE y normalizacion RMSNorm, afinado con instrucciones y especializado en tareas de codigo. Sobre esa base, este artefacto aplica una cuantizacion int4 de precision mixta: determinadas capas o tensores se mantienen en mayor precision mientras el grueso se comprime a 4 bits, con kernels TinyGEMM para acelerar la multiplicacion de matrices empaquetadas. El sufijo "tpot-f13" sugiere un ajuste orientado a reducir el tiempo por token de salida, aunque no se documenta el procedimiento exacto.

No se dispone de informacion sobre el dataset de calibracion de la cuantizacion, el numero de tokens empleados, ni si hubo etapas adicionales de RLHF/DPO mas alla del afinado original de Qwen. Tampoco se detalla la politica exacta de que capas quedan en 8 bits y cuales en 4 bits. El tag "custom_code" indica que la carga requiere codigo personalizado incluido en el repositorio, no solo transformers estandar.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre codigo: explicacion, refactorizacion y correccion de fragmentos.
- Generacion de texto conversacional con formato de chat (pipeline text-generation, tag conversational).
- Soporte de tool calling y function calling: heredado del modelo base Instruct, aunque no verificado en esta cuantizacion.
- Capacidades multilingues: no confirmadas para este artefacto; el modelo base soporta varios idiomas.
- Modo thinking: no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Autocompletado de codigo en IDE con recursos limitados: al ocupar aproximadamente 1.3 GB en disco y una huella de VRAM reducida, puede ejecutarse en portatiles con GPU integrada o modesta para sugerencias en linea.
- Asistente de refactorizacion local: integrado en un plugin de editor, permite reescribir funciones y explicar cambios sin enviar codigo a la nube, util en entornos con requisitos de privacidad.
- Generacion de tests unitarios: dado un fragmento de codigo, produce casos de prueba; su tamano permite ejecutarlo en CI con GPU compartida.
- Chatbot de soporte tecnico para desarrolladores: responde preguntas sobre APIs y errores de compilacion en conversaciones multi-turno, siempre que el contexto efectivo se valide empiricamente.
- Prototipado rapido de pipelines de agentes: su soporte de tool calling (heredado) permite experimentar con llamadas a funciones en entornos de bajo coste.
- Educacion y formacion: explicacion de conceptos de programacion y correccion de ejercicios en local, sin dependencia de servicios externos.
- Evaluacion de tecnicas de cuantizacion: sirve como banco de pruebas para comparar int4mix frente a fp16 en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones de perplejidad o TPOT medidos para este artefacto concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB con cuantizacion int4, dependiendo de la longitud de contexto y del overhead de los kernels TinyGEMM.
- GPU recomendadas: cualquier GPU con soporte de operaciones int4 empaquetadas; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con custom_code (requerido por el tag); compatibilidad con vLLM, llama.cpp u Ollama no confirmada y probablemente limitada por los kernels TinyGEMM y el formato empaquetado.
- Latencia y throughput: no disponibles; el sufijo "tpot" indica que el artefacto fue optimizado para tiempo por token, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f13 | 961M (cuantizado) | no disponible | apache-2.0 | Gated en HF | Cuantizacion int4mix de terceros, sin benchmarks |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | contexto largo (segun model card original) | apache-2.0 | Publico en HF | Modelo base oficial, fp16/bf16, con benchmarks publicados por Qwen |
| Qwen/Qwen2.5-Coder-0.5B-Instruct | 0.5B | contexto largo | apache-2.0 | Publico en HF | Alternativa mas pequena para entornos muy limitados |
| deepseek-ai/DeepSeek-Coder-1.3B-Instruct | 1.3B | 16K (segun model card original) | licencia propia de DeepSeek | Publico en HF | Competidor directo en tamano para tareas de codigo |

## Limitaciones y advertencias

- Artefacto de terceros: no lo publica el equipo de Qwen; la calidad de la cuantizacion no esta avalada por el desarrollador original.
- Sin benchmarks publicados: no hay evidencia de la degradacion de calidad respecto al modelo base en fp16/bf16.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar su uso automatizado en produccion.
- Dependencia de custom_code: la carga exige el codigo incluido en el repositorio; la portabilidad a otros runtimes (vLLM, llama.cpp, TGI) no esta garantizada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en APIs poco conocidas o codigo de nicho.
- Sesgos: no documentados para este artefacto; hereda los del modelo base, no auditados aqui.
- Contexto e idiomas no confirmados: la longitud de contexto efectiva tras la cuantizacion y el soporte multilingue no estan verificados.
- Uso comercial: la licencia apache-2.0 del modelo base permite uso comercial, pero conviene revisar las condiciones del gate y del codigo personalizado incluido.
- Fecha de creacion futura en los metadatos (2026-12-10): posible inconsistencia que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raasa/Qwen2.5-Coder-1.5B-Instruct-int4mix-coder15_tpot-f13
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de Qwen2.5-Coder (GitHub): https://github.com/QwenLM/Qwen2.5-Coder
- Blog de Qwen2.5-Coder: https://qwenlm.github.io/blog/qwen2.5-coder/
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
