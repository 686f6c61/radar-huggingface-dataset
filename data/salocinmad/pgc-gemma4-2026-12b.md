# Salocinmad/PGC-Gemma4-2026-12B

## Resumen

PGC-Gemma4-2026-12B es un ajuste fino supervisado (SFT) en español del modelo Gemma 4 12B de Google, especializado en el Plan General de Contabilidad español vigente a finales de 2026 (RD 1514/2007, RD 1515/2007, resoluciones del ICAC, resoluciones DGSJFP de mayo de 2026 y doctrina BOICAC 2008-2026). Lo desarrolla el usuario Salocinmad y se publica bajo licencia apache-2.0 con pesos en safetensors y GGUF.

El modelo resuelve un problema acotado pero crítico para despachos, asesorías y desarrolladores de software contable: generar asientos contables cuadrados al céntimo, clasificar y valorar cuentas según el Cuadro de Cuentas, detectar errores contables y citar la normativa aplicable (PGC, RICAC, BOICAC). Se entrena íntegramente con el dataset público PGC-Espanol-2026-Dataset, de 8.131 ejemplos con 9.039 asientos verificados con aritmética Decimal exacta.

Su relevancia radica en que combina un modelo base de 12B con dos ramas de entrenamiento (LoRA en BF16 y QLoRA en 4-bit NF4) exportadas a Q4_K_M y Q8_0, lo que permite desplegarlo desde una GPU consumer de 8-12 GB hasta una A40 de 48 GB manteniendo un benchmark interno del 100 % de cuadre y 85 % de recall en 24 casos no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 12B (tipo de atención y detalles internos no disponibles) |
| Parametros totales | 12B (según el nombre del modelo; el recuento no está verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | No indicada en la ficha; el entrenamiento usó max_seq_length de 4096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; entrenamiento con LoRA en BF16 y QLoRA en 4-bit NF4 |
| Idiomas soportados | Español (es) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato gemma4_unified) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it` (pesos compatibles empaquetados por Unsloth a partir de `google/gemma-4-12b-it`) y aplica un ajuste fino supervisado con LoRA sobre las capas de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con r=32, alpha=64 y dropout 0. Se entrenaron dos ramas sobre el mismo dataset: LoRA16 en BF16 (learning rate 1e-4, loss 0,4868, 91,6 min) y QLoRA4 en 4-bit NF4 (learning rate 2e-4, loss 0,4517, 81,2 min), ambas durante 2 épocas con packing, batch 1, acumulación de gradiente 4, optimizador adamw_8bit, scheduler coseno y warmup del 5 %. El hardware fue una NVIDIA A40 de 48 GB en RunPod Secure Cloud con Unsloth 2026.12.17, PyTorch 2.16.0+cu132, Transformers 5.27.1, TRL 1.20.0, PEFT 0.22.0 y bitsandbytes 0.51.0.

El dataset contiene 8.131 ejemplos (7.318 de entrenamiento y 813 de evaluación) con 9.039 asientos verificados al céntimo, sin errores de cuadre, cuentas inválidas, duplicados ni fuga entre splits. Las fuentes son el PGC Normal consolidado (892 códigos del Cuadro de Cuentas, 30 bloques de Marco Conceptual y NRV, 390 definiciones de la Quinta Parte), el PGC Pymes (762 códigos), cuatro resoluciones del ICAC (Ingresos 2021, Instrumentos financieros 2019, Impuesto sobre Beneficios 2016, Inmovilizado Material 2013), las resoluciones DGSJFP del 19/05/2026 sobre modelos de Cuentas Anuales 2026 y 381 consultas BOICAC de 2008 a 2026. La distribución es: asientos prácticos 62,2 %, clasificación y valoración 17,0 %, auditoría y errores 14,1 % y BOICAC 6,7 %.

Una innovación operativa destacable es el `chat_template.jinja` incluido, que elimina el stub vacío de canal de pensamiento (etiquetas think) para que llama.cpp, Ollama y LM Studio usen exactamente el mismo prefijo `<|turn>model\n` visto durante el entrenamiento, evitando desajustes entre train e inferencia.

## Capacidades

- Generación de asientos contables contables verificados con aritmética exacta Decimal (cuadre al céntimo).
- Clasificación y valoración contable: códigos de 3 y 4 dígitos del Cuadro de Cuentas, Normas de Registro y Valoración, diferencias entre PGC Normal y PGC Pymes.
- Detección y ajuste de errores contables (casos de auditoría).
- Cita de normativa oficial: RD 1514/2007, RD 1515/2007, RICAC y consultas BOICAC.
- Generación de texto conversacional en español (`conversational`, pipeline `text-generation`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes o visión en la información disponible.

## Casos de uso

- Automatización de asientos en software de contabilidad: el modelo genera propuestas de asiento a partir de descripciones de operaciones, con verificación exacta al céntimo, integrándose como servicio de sugerencia en herramientas tipo ERP contable.
- Validación previa de asientos antes del cierre contable: detecta desequilibrios y cuentas inválidas apuntando a la cuenta correcta según el Cuadro de Cuentas vigente en 2026.
- Asistencia a auditores en detección de errores: la rama de auditoría del dataset (14,1 % de ejemplos) permite revisar apuntes sospechosos y proponer ajustes fundamentados.
- Consulta normativa de BOICAC: responde preguntas sobre criterio del ICAC citando la consulta aplicable de las 381 incluidas (2008-2026), útil como base de conocimiento para asesorías fiscales y contables.
- Clasificación entre PGC Normal y PGC Pymes: al incluir ambos planes, ayuda a determinar qué marco contable aplica a una entidad y a ajustar la codificación según el plan.
- Generación de memorias y cuentas anuales: con las resoluciones DGSJFP de mayo de 2026 sobre modelos CNAE-2025 y Modelo IP en el dataset, sirve de apoyo para preparar los modelos oficiales de cuentas anuales 2026.
- Formación interna de equipo junior de contabilidad: desplegable en Ollama o llama.cpp local para un asistente privado que explica criterios y propone asientos sin salida de datos a la nube.

## Benchmarks y rendimiento

El autor publica un benchmark interno sobre 24 casos estratificados nunca vistos en entrenamiento (de las dos ramas entrenadas), con evaluación determinista (do_sample=False, seed=2026). No se identifican en la información proporcionada comparaciones con modelos estándar (MMLU, HumanEval, GSM8K) ni datos completos de la tabla de resultados.

| Metrica | QLoRA4 | LoRA16 |
|---|---|---|
| Cuadre de asientos | 100 % | 100 % |
| Cuentas validas | 100 % | 100 % |
| Recall | 85,0 % | 85,0 % |
| Cita normativa | 100 % | 100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 8-12 GB con GGUF Q4_K_M (6,87 GiB de archivo) y 14-16 GB con GGUF Q8_0 (11,80 GiB).
- GPU de entrenamiento usada: NVIDIA A40 48 GB; para inferencia no se requieren especificaciones altas.
- Cabe en GPU consumer: sí, con modelos de 12 a 24 GB (por ejemplo, RTX 3060 12 GB para Q4_K_M, RTX 4090 o RTX 5080 para Q8_0).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (con el `chat_template.jinja` incluido) y endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables especializados en contabilidad española en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGC-Gemma4-2026-12B | 12B (no verificado) | no disponible (entrenado a 4096) | Interno: 100 % cuadre, 85 % recall | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializado en un dominio muy estrecho: fuera de contabilidad española su rendimiento no está evaluado y no hay comparación con el modelo base.
- El benchmark del autor se basa en solo 24 casos, por lo que las métricas tienen una varianza alta y no equivalen a una validación independiente.
- Riesgo de alucinación en citas normativas o referencias a consultas BOICAC concretas no presentes en el dataset; conviene verificar citas antes de uso profesional.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño real de pesos.
- Solo se declara idioma español; no se documenta cobertura multilingüe.
- La licencia del modelo es apache-2.0, pero el modelo base Gemma de Google tiene sus propios términos que deben revisarse antes de uso comercial.
- Depende de la exactitud del `chat_template.jinja` incluido; usar plantillas distintas puede degradar el rendimiento según el propio autor.
- El repositorio ocupa 41,2 GB; no descargar la totalidad si solo se necesita un GGUF.
- La fecha de vigencia normativa (diciembre de 2026) implica que resoluciones posteriores no están cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Salocinmad/PGC-Gemma4-2026-12B
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Pesos base empaquetados por Unsloth: https://huggingface.co/unsloth/gemma-4-12b-it
- Dataset: https://huggingface.co/datasets/Salocinmad/PGC-Espanol-2026-Dataset
