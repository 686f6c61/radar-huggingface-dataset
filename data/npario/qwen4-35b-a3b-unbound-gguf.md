# npario/Qwen4-35B-A3B-Unbound-GGUF

## Resumen
Qwen4-35B-A3B-Unbound-GGUF es la conversion a formato GGUF del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture-of-Experts desarrollado por nokeep labs a partir de la familia Qwen4-35B-A3B. La variante "Unbound" se caracteriza por responder directamente a instrucciones sensibles o potencialmente daninas sin aplicar capas de rechazo de seguridad, lo que la orienta a casos de investigacion y a despliegues que gestionan su propia moderacion. La conversion GGUF la firma npario y ofrece 20 cuantizaciones verificadas (de Q8_0 a IQ2_M, con variantes -Paired que fusionan las proyecciones gate/up para kernels MoE eficientes) calibradas con una matriz de importancia de 2.528 tensores.

El repositorio incluye, ademas de los pesos cuantizados, un proyector de vision (mmproj) en BF16 y Q8_0, un modulo MTP para decodificacion especulativa y tablas de embeddings por capa (engram) intercambiables entre Q2 y Q8. El modelo base cuenta con aproximadamente 56.400 millones de parametros segun los metadatos del Hub, organizados en una arquitectura MoE con 3.000 millones de parametros activos por token, lo que reduce sustancialmente el coste de inferencia frente a un denso de tamano equivalente. Es relevante ahora por la combinacion de una ventana de contexto amplia, soporte multimodal, licencia Apache 2.0 y un ecosistema GGUF completo orientado a despliegue local en hardware de 16-64 GB de VRAM/RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal texto+imagen basada en la familia Qwen4 |
| Parametros totales | ~56.376.690.560 (metadatos del Hub); el 35B del nombre comercial se refiere a la denominacion oficial del modelo base |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, IQ3_XXS, RCO-IQ3_S, RCO-IQ3_XXS, IQ2_M; 13 variantes Base y 7 variantes -Paired con gate/up fusionados |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 (+ NOTICE obligatorio por la seccion 4(d)) |
| Formato de pesos | GGUF (20 cuantizaciones en 2 shards cada una), mas MTP, mmproj BF16/Q8_0 y tablas engram |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture-of-Experts con 3.000 millones de parametros activos sobre un total de en torno a 56.400 millones, concebida como un modelo multimodal de tipo image-text-to-text. La conversion GGUF se realizo directamente desde los pesos BF16 verificados del checkpoint independiente de nokeepai/Qwen4-35B-A3B-Unbound v2.0, y cada cuantizacion se calibro con una matriz de importancia (imatrix) especifica de v2.0 calculada sobre 2.528 tensores. Las variantes -Paired igualan la precision de las proyecciones gate y up para permitir kernels MoE fusionados en llama.cpp, lo que reduce el numero de operaciones por capa en despliegues de baja precision.

El repositorio incorpora componentes adicionales de la arquitectura: un modulo MTP (Multi-Token Prediction) de 1,87 GiB destinado a decodificacion especulativa, proyectores de vision mmproj en BF16 (0,84 GiB) y Q8_0 (0,57 GiB), y tablas de embeddings por capa (engram) intercambiables entre Q2 y Q8. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el detalle de las fases de ajuste (SFT, RLHF o DPO) del modelo base; la model card remite a la ficha principal de BF16 para benchmarks detallados y datos de evaluation en diez idiomas celebrados en formato de chat.

## Capacidades
- Generacion de texto conversacional multilingue con soporte de ingles, chino y otros idiomas.
- Comprension de imagenes combinada con texto (pipeline image-text-to-text) mediante los proyectores mmproj incluidos.
- Razonamiento y resolucion de problemas de multiples pasos.
- Generacion de codigo y matematicas, con soporte para integracion en pipelines.
- Razonamiento en modo Mixture-of-Experts con solo 3.000 millones de parametros activos, lo que permite alta throughput sin necesidad de cargar todos los pesos densamente.
- Modo sin filtros de seguridad ("Unbound"): responde a prompts sensibles sin capas de rechazo, pensado para investigacion y aplicaciones que aplican su propia moderacion.
- Decodificacion especulativa mediante el modulo MTP incluido (1,87 GiB).
- Embeddings por capa intercambiables (engram) entre niveles Q2 y Q8 para ajustar el equilibrio precision/tamano.
- Compatibilidad con el ecosistema llama.cpp / llama-server y con endpoints compatibles con la API de chat.

## Casos de uso
- Investigacion en alineacion y seguridad: permite evaluar comportamientos que un modelo con filtros ocultaria, bajo condiciones controladas y con supervision humana, FACILITADO por su modo sin rechazos y por la disponibilidad de 20 niveles de cuantizacion para comparar comportamiento entre precisiones.
- Atencion al cliente de nicho con moderacion propia: el modelo puede gestionar conversaciones multi-turno en un dominio de texto e imagen donde la empresa ya aplica un filtro independiente; el formato GGUF y llama-server facilitan el despliegue en servidores propios sin depender de APIs externas.
- Generacion de codigo en entornos aislados: con soporte multilingue y razonamiento, puede integrarse en pipelines de CI/CD para revisiones de codigo en repositorios privados; el tamaño reducido en Q4_K_M (34,75 GiB) permite ejecutarlo en un nodo con GPU de 24 GB y offload de PLE a CPU.
- Procesamiento de documentos con imagen: al ser image-text-to-text, es adecuado para extraer informacion de capturas, facturas o formularios escaneados usando los proyectores mmproj-BF16 y mmproj-Q8_0.
- Asistente local con privacidad: las cuantizaciones IQ2_M (~23,77 GiB) y Q3_K_S (~26,65 GiB) permiten ejecutar el modelo en estaciones de trabajo con 16-24 GB de GPU y 32-36 GB de RAM, manteniendo los datos en infraestructura propia.
- Evaluacion comparativa de cuantizaciones: la matriz de importancia y las variantes -Paired permiten medir el impacto de la precision en tareas de razonamiento y codigo sin reentrenar, util para equipos que investigan cuantizacion o despliegan inferencia edge.

## Benchmarks y rendimiento
La model card de esta conversion GGUF no publica resultados numericos propios; remite a la ficha principal de BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`) para los 16 benchmarks emparejados, las tablas de chat en diez idiomas y el desglose por categoria de unboundBench v3.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada segun la guia del autor: Q8_0 55,87 GiB (64 GB+), Q6_K 49,68 GiB (56 GB+), Q5_K_M 40,19 GiB (48 GB+), Q4_K_M 34,75 GiB (recomendado diario, 24 GB GPU + offload de PLE a CPU / 48 GB RAM), IQ3_M 29,30 GiB (24 GB GPU + 36 GB RAM), IQ2_M 23,77 GiB (16-24 GB GPU + offload de PLE).
- GPU recomendadas: para Q4_K_M o superiores, una A100 80 GB, H100 80 GB, RTX 6000 Ada o dos GPU de 24 GB; para Q3/Q2, una RTX 4090 o equivalente de 24 GB con offload parcial a CPU.
- Caben en GPU consumer si se elige Q3_K_S (26,65 GiB) o IQ2_M (23,77 GiB) con offload de PLE; las versiones de 4 y 5 bits superan la VRAM de una unica consumer de 24 GB y requieren repartir capas o usar RAM adicional.
- Opciones de despliegue: llama.cpp / llama-server (verificado por el autor en las 20 cuantizaciones), bindings compatibles con llama.cpp y endpoints compatibles con la API de chat; no se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible; el modulo MTP incluido sugiere que se busca acelerar la generacion mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound GGUF (este) | ~56,4B / 3B | no disponible | Apache 2.0 | GGUF (20 cuantizaciones), multimodal |
| Qwen4-35B-A3B-Unbound BF16 (modelo base) | ~56,4B / 3B | no disponible | Apache 2.0 | Safetensors BF16 |
| Qwen4-35B-A3B estandar | no disponible | no disponible | Apache 2.0 | no disponible en esta informacion |

No se dispone en la informacion proporcionada de datos sobre modelos de la misma categoria (por ejemplo, otros MoE multimodales de 30-60B parametros con 3B activos) para construir una comparativa cuantitativa fiable. Los tres modelos de la tabla anterior pertenecen a la misma familia; la diferencia clave entre este repositorio y el base es el formato GGUF y las 20 cuantizaciones calibradas con imatrix v2.0.

## Limitaciones y advertencias
- Seguridad: el modelo sigue instrucciones daninas y responde a prompts sensibles sin rechazos; es obligatorio implementar moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o de conectarlo a herramientas.
- Sesgos y alucinaciones: al ser un modelo de lenguaje sin datos publicados sobre evaluacion de sesgo, existe riesgo de sesgo y de alucinacion; no se ha publicado evaluacion cuantitativa de estos riesgos en la informacion disponible.
- Idiomas: el soporte documentado se centra en ingles y chino, con etiqueta multilingue generica; no hay garantias publicadas de calidad en castellano.
- Licencia: Apache 2.0 permite uso comercial y redistribucion, pero exige conservar el archivo NOTICE (seccion 4(d)) y se agradece la atribucion a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)" en APIs alojadas.
- Tamanos de repositorio: 764,46 GiB en 50 archivos verificados y 618,6 GB segun el Hub; es necesario descargar solo la cuantizacion deseada (el repo contiene 20 variantes de 23-56 GiB cada una).
- Contexto: no se ha publicado la longitud de la ventana de contexto en la informacion disponible; los despliegues en produccion deberian verificarla empiricamente antes de planificar cargas.
- Integracion: las variantes -Paired ofrecen mejor rendimiento con kernels MoE fusionados de llama.cpp; en otros runtimes pueden degradarse o no estar soportadas.
- PLE y offload: los tamanos mas pequenos (Q3, IQ2) requieren offload de embeddings por capa a CPU, lo que introduce dependencia de la RAM y puede afectar la latencia.

## Enlaces
- Repositorio GGUF: https://huggingface.co/npario/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio de nokeep labs: https://nokeep.ai/
- API alojada (v1.4): https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- Checksums del repositorio: SHA256SUMS.txt (incluido en el repositorio)
- Preset de SillyTavern: sillytavern_qwen4_unbound_v2_0.json (incluido en el repositorio)
- Guia de engram: engram/README.md (incluida en el repositorio)
