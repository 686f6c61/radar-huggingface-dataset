# UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus

## Resumen

Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus es una cuantizacion post-entrenamiento del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por el usuario UniversalMetricMismatch bajo el identificador de libreria `vcore-l1-certified`. Se presenta como el resultado de aplicar el motor de cuantizacion V-CORE (l1)-Certified v5.0, que el autor describe como formalmente verificado en Lean 4 y basado en medianas l1, compensacion de curvatura entre capas y codigos esfericos hiperbolicos E8. El objetivo declarado es reducir el peso en disco manteniendo cotas de error verificadas formalmente.

El modelo base es un transformer decoder-only de Qwen2.5 en su variante Instruct de 0.5B, orientado a generacion de texto y conversacion. La cuantizacion mezcla precisiones: segun la model card, 168 proyecciones lineales quedan en INT4 por bloques y 122 tensores criticos (incluidas las embeddings atadas) permanecen en FP16, con una ratio de compresion declarada de 2,08x (de 942,3 MB a 453,6 MB). El repo ocupa 1,4 GB y el recuento real de parametros en safetensors es de 326.548.168, coherente con el modelo base.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion con verificacion formal, un enfoque poco habitual; por otro, advierte de que el artefacto depende de una libreria propia (`vcore-l1-certified`) y de un formato binario `.vcore` no estandar, lo que limita su uso directo con el ecosistema Transformers convencional. La informacion disponible procede casi exclusivamente de la model card del autor y no incluye evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado con V-CORE (l1)-Certified v5.0 |
| Parametros totales | 326.548.168 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | INT4 por bloques en 168 proyecciones lineales; FP16 en 122 tensores criticos (incluidas embeddings atadas); 0 capas en 1,58-bit; 0 capas en E8 esferico |
| Idiomas soportados | en (segun metadatos y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en el repo; bundle binario `.vcore` para el runtime nativo |
| Tamano del repo | 1,4 GB |
| Ratio de compresion declarada | 2,08x (942,3 MB a 453,6 MB) |
| Libreria requerida | vcore-l1-certified |
| Descargas / likes | 1253 / 1 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5 en su variante Instruct de 0,5B parametros. Sobre el se aplica una cuantizacion post-entrenamiento (PTQ) mediante el motor V-CORE (l1)-Certified v5.0, que el autor describe como basado en medianas l1, compensacion de curvatura entre capas (Cross-Layer curvature compensation) y codigos esfericos hiperbolicos E8. La asignacion de precision se realiza con un esquema denominado EM-Tomography Hybrid Layer Allocation: de 290 tensores, 168 proyecciones lineales usan INT4 por bloques con filtrado de resonancia Optimus v6 y rotacion de gauge Walsh-Hadamard (H8), mientras que 122 tensores criticos, incluidas las embeddings atadas, se mantienen en FP16.

La model card declara verificacion formal en Lean 4 (27 modulos, 0 sorry) con una cota certificada de deriva maxima por bloque de 0,0965, por debajo del umbral de estabilidad de 0,1300 indicado para modelos de 0,5B, y una comprobacion matricial de Freivalds superada. No se documentan datos de entrenamiento adicionales, tokens de ajuste, ni procesos de RLHF o DPO propios de esta cuantizacion: las capacidades de instruccion provienen integramente del modelo base Qwen2.5-0.5B-Instruct. No hay informacion sobre decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y resolucion de tareas matematicas sencillas, limitadas por el tamano de 0,5B del modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el autor afirma preservar el razonamiento paso a paso, sin evidencia independiente.
- Capacidades multilingues: limitadas a ingles segun los metadatos (`language: en`).
- Capacidades especiales: ninguna adicional (sin vision, sin audio, sin modo thinking explicito).
- Ejecucion nativa en C++17 con AVX2 en modo integer-only Q14 mediante el binario `vcore-run`.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno con un coste computacional muy bajo, adecuado para entornos de desarrollo y pruebas de concepto donde no se requiere alta precision.
- Despliegue en hardware de gama baja o entornos embebidos: con 326 millones de parametros y pesos mixtos INT4/FP16, cabe en GPUs de consumo modestas o incluso en CPU, lo que permite ejecutar inferencia local sin infraestructura dedicada.
- Generacion de texto auxiliar en pipelines de datos: clasificacion, resumen o reescritura de fragmentos cortos en ingles donde el throughput importa mas que la calidad maxima.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio para investigadores que quieran comparar el enfoque V-CORE con otras tecnicas PTQ (GPTQ, AWQ) sobre un mismo modelo base.
- Docencia y experimentacion con verificacion formal: el certificado Lean 4 y la cota de deriva permiten ilustrar como se aplican metodos formales al analisis de errores de cuantizacion.
- Pruebas de integracion del runtime `vcore-l1-certified`: sirve para validar el flujo de carga con `VCoreModelForCausalLM`, la cache `VCoreDynamicCache` y el binario nativo en modo integer-only antes de escalar a modelos mayores.
- Generacion de codigo en entornos con restricciones de memoria: para autocompletado o sugerencias simples en ingles, siempre que se acepte la perdida de calidad frente al modelo base en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas de la cuantizacion (deriva maxima por bloque de 0,0965, ratio de compresion de 2,08x y fidelidad de embeddings atadas de 1,0000), sin comparaciones en MMLU, HumanEval, GSM8K ni tareas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle `.vcore` ocupa 453,6 MB y el repo 1,4 GB; en la practica, la inferencia en FP16 mixto requiere aproximadamente 1-2 GB de VRAM, y el modo integer-only Q14 reduce aun mas el consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien funciona en A100 o H100, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU con AVX2.
- Opciones de despliegue: el flujo documentado usa la libreria `vcore-l1-certified` con `VCoreModelForCausalLM` y `VCoreDynamicCache`, o el binario nativo `vcore-run` en C++17 con AVX2. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus | 326,5 M | no disponible | INT4/FP16 mixta | apache-2.0 | Hugging Face, requiere libreria propia |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M (nominal) | 32 768 tokens (segun documentacion de Qwen2.5) | FP16/BF16 original | apache-2.0 | Hugging Face, ecosistema Transformers estandar |
| Qwen2.5-0.5B-Instruct en GGUF (comunidad) | ~494 M | 32 768 tokens | Q4_K_M, Q5_K_M, Q8_0, etc. | apache-2.0 | Hugging Face, compatible con llama.cpp y Ollama |

La comparativa se limita al ecosistema Qwen2.5 porque no se dispone de datos de rendimiento de esta cuantizacion frente a alternativas de otros autores. La diferencia principal frente al modelo base y a las cuantizaciones GGUF comunitarias es la dependencia de una libreria no estandar y la ausencia de evaluaciones publicas de calidad.

## Limitaciones y advertencias

- Dependencia de una libreria propietaria del autor (`vcore-l1-certified`) y de un formato binario `.vcore` no estandar; no es cargable directamente con `transformers` sin instalar dicho paquete.
- Ausencia total de benchmarks publicos: no hay evidencia independiente de que la calidad se preserve tras la cuantizacion, mas alla de las cotas teoricas declaradas por el autor.
- Modelo base de solo 0,5B parametros: capacidad limitada para razonamiento complejo, matematicas avanzadas y generacion de codigo no trivial.
- Idioma restringido a ingles segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no confirmada para esta cuantizacion; conviene verificar experimentalmente si se mantiene la ventana del modelo base.
- Riesgo de alucinacion inherente a un modelo de este tamano, agravado por la cuantizacion INT4 en parte de las capas.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen2.5, sin analisis especifico.
- Licencia apache-2.0 permite uso comercial, pero la cadena de dependencias (libreria `vcore-l1-certified`) debe revisarse por separado antes de llevarla a produccion.
- El modelo tiene 1 like y un volumen de descargas moderado (1253); no hay senales de validacion por parte de la comunidad.
- Las afirmaciones de verificacion formal en Lean 4 y de comprobacion de Freivalds no han sido auditadas de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-0.5B-Instruct-V-CORE-L1-Optimus
- Repositorio del motor V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
