# Vecburn/VecitAI-Mini-4B

## Resumen
VecitAI-Mini-4B es un modelo de lenguaje de 3.836 millones de parámetros desarrollado por Vecburn, orientado a la generación de texto conversacional en inglés. Su propósito declarado es explicar en lenguaje llano los resultados de pruebas de encendido en caliente (hot-fire) de motores cohete y sugerir qué comprobar a continuación, operando de forma offline y sin capacidad de modificar los datos de prueba.

El modelo se distribuye en formato transformers con pesos safetensors y está construido sobre la arquitectura phi3, según las etiquetas del repositorio de Hugging Face. Se publica bajo licencia MIT y su ventana de contexto, tipos de cuantización e idiomas adicionales no están documentados en la información disponible. Es relevante porque muestra la tendencia a modelos de dominio vertical especializados (en este caso, diagnóstico de datos de ensayos de propulsión) que priorizan ejecución local y soberanía del dato sobre capacidades generalistas.

Con 0 descargas y 1 like en el Hub en el momento de la consulta, se trata de un lanzamiento muy reciente (creado el 25 de diciembre de 2026) y con poca tracción pública, por lo que debe evaluarse como modelo experimental en lugar de infraestructura consolidada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | phi3 (transformer decoder-only, según tags del Hub) |
| Parámetros totales | 3.836.021.760 (~3,84 B) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye pesos safetensors; puede convertirse a GGUF con herramientas externas, aunque no está documentado por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
VecitAI-Mini-4B sigue la arquitectura phi3 en su variante de ~3,8 B de parámetros (etiqueta `phi3` en el Hub), un transformer decoder-only con ~8,6 GB de tamaño de repositorio en precisiones de pesos estándar. No hay información disponible sobre la composición del dataset de entrenamiento, el número de tokens procesados, técnicas de alineación (RLHF, DPO, SFT) ni sí se aplicó destilación desde otro modelo.

La model card no describe innovaciones técnicas propias. El diseño del producto Vecburn combina el modelo con comprobaciones físicas, patrones de fallo conocidos y comparación contra pruebas de referencia para señalizar anomalías; el modelo actúa como capa de explicación en lenguaje natural sobre esas salidas deterministas, no como motor de diagnóstico único.

## Capacidades
- Generación de texto y conversación multi-turno en inglés (pipeline `text-generation`, `conversational`).
- Explicación en lenguaje llano de resultados de pruebas hot-fire y sugerencias de próximo paso de comprobación.
- Operación offline: no requiere conectividad para inferencia.
- Lectura de datos de prueba sin capacidad de modificarlos (por diseño del producto).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y text-generation-inference (`text-generation-inference`).
- **No documentado:** tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio, modo de pensamiento (etiquetas think), código, matemáticas o multilingüismo más allá del inglés. La información disponible no confirma ninguna de estas capacidades.

## Casos de uso
- **Diagnóstico de pruebas hot-fire de motores cohete:** el modelo recibe salidas de ensayos y genera explicaciones en inglés llano sobre qué ha podido fallar y qué comprobar a continuación, apoyado en las comprobaciones físicas de Vecburn. Adecuado por su naturaleza offline y porque los datos de prueba no salen del equipo del cliente.
- **Asistente de chat interno para equipos de propulsión:** mediante la integración en el chat de Vecburn (chat.vecburn.com), el modelo responde consultas sobre pruebas concretas sin exponer datos a servicios en la nube.
- **Post-procesado de informes técnicos:** el modelo puede transformar salidas tabulares o logs de ensayo en resúmenes en inglés legibles por personal no especialista.
- **Integración en pipelines de TGI o endpoints de Hugging Face:** al ser `endpoints_compatible`, puede desplegarse detrás de una API compatible con OpenAI/HTTPServer de TGI para consumo desde aplicaciones propias.
- **Pre-triage de anomalías en laboratorio:** combinado con las comprobaciones deterministas de Vecburn, sirve como primera capa de señalización antes de que un ingeniero revise manualmente los datos.
- **Evaluación en entornos aislados (air-gapped):** al ser un modelo de ~3,8 B con pesos MIT, puede empaquetarse en imágenes Docker sin acceso a internet para uso en instalaciones industriales cerradas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en bf16/fp16: aproximadamente 7,7 GB de pesos (3,84 B × 2 bytes), más overhead de KV-cache; en torno a 10–12 GB para contextos moderados.
- En cuantización 8 bits: ~4,2–4,5 GB de pesos.
- En cuantización 4 bits (GGUF Q4_K_M, generado fuera del repo): ~2,2–2,5 GB de pesos y ~3–4 GB con KV-cache.
- GPU recomendadas: cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 sin problemas; también en GPUs consumer de 16 GB (RTX 4080) en bf16 con contexto moderado, y en GPUs de 8–12 GB si se cuantiza.
- GPUs de datacenter (A100, H100) sobran para este tamaño y son útiles para servir a varios usuarios con TGI.
- Opciones de despliegue documentadas soportadas por el repositorio: transformers, text-generation-inference (TGI) y Hugging Face Inference Endpoints. Otras herramientas como vLLM, llama.cpp u Ollama no están declaradas por el autor, aunque el modelo es susceptible de convertirse a GGUF.
- Latencia y throughput: no documentados. Como referencia orientativa —no dato del autor— un modelo de ~3,8 B en una RTX 4090 suele entregar decenas de tokens por segundo en bf16, pero no se proporcionan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| VecitAI-Mini-4B (Vecburn) | ~3,84 B | no disponible | inglés | MIT | Dominio aeroespacial / hot-fire |
| Phi-3-mini-4k-instruct (Microsoft) | ~3,8 B | 4 096 tokens | inglés y otros | MIT | Propósito general |
| Phi-3.5-mini-instruct (Microsoft) | ~3,8 B | 128 000 tokens | multilingüe | MIT | Propósito general con contexto largo |
| Qwen2.5-3B-Instruct (Alibaba) | ~3,1 B | 32 768 tokens | multilingüe | Apache-2.0 | Propósito general |

La comparación con Phi-3-mini y Phi-3.5-mini es natural por compartir arquitectura y tamaño. Qwen2.5-3B se incluye como alternativa comparable en peso con licencia permisiva y mejor cobertura multilingüe. Los datos de contexto de VecitAI-Mini-4B no están disponibles, por lo que no es posible comparar directamente en esa dimensión.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al entrenarse presumiblemente en un dominio industrial concreto (pruebas hot-fire), su comportamiento fuera de ese dominio puede ser errático.
- Riesgo de alucinación: no documentado oficialmente. Cualquier recomendación técnica generada por el modelo debe ser validada por ingenieros; el propio autor indica que el modelo explica resultados pero no los modifica.
- Solo soporta inglés; no se anuncia multilingüismo.
- La longitud de contexto no está declarada; asumir ventanas cortas (típicas de phi3-mini, 4k) salvo que se verifique en la configuración del repo.
- La licencia MIT permite uso comercial sin restricciones más allá de la atribución; los datos de entrenamiento y su procedencia no se documentan.
- Con 0 descargas y publicación muy reciente (diciembre de 2026), no hay evidencia pública de robustez ni de mantenimiento continuado.
- No hay benchmarks publicados que permitan verificar calidad frente a Phi-3 o Qwen2.5.
- La «compatibilidad con text-generation-inference» declarada como tag no garantiza que la configuración de contexto o chat template esté lista para producción; conviene revisar los archivos del repo.

## Enlaces
- Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-4B
- Web oficial: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
