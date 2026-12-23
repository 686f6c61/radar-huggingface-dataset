# ThowiLabs/Qwen4-35B-A3B-Cyber-repack

## Resumen

ThowiLabs/Qwen4-35B-A3B-Cyber-repack es un empaquetado (repack) de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, una variante orientada a ciberseguridad de la familia Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El repack combina los quants de sergiogmn/Qwen4-35B-A3B-Cyber-GGUF con la receta Vector de PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF, que separa la tabla PLE (Positional-Layer Embeddings) a RAM del sistema para reducir la huella de VRAM.

El paquete incluye cuantizaciones desde IQ2_S (13,39 GB de tronco) hasta Q8_0 (45,01 GB), un proyector multimodal mmproj en BF16 de 0,90 GB para vision, un adaptador LoRA de 74 MB y un script de arranque adaptativo (`serve.sh`) que detecta el GGUF, presupuesta VRAM y asigna contexto automaticamente. El modelo soporta ventanas de contexto de hasta 262.144 tokens en configuraciones de 24 GB de VRAM y esta publicado bajo licencia Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con contexto de 262K en GPUs de 16-24 GB (T4, L4) mediante la separacion de la tabla PLE a RAM, algo que normalmente requeriria GPUs de 48-80 GB. La model card documenta una prueba de agente de seguridad en IQ3_XXS sobre L4 24 GB con resultados mixtos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (metadatos Hub); 35B segun nomenclatura del modelo |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | Hasta 262.144 tokens (segun configuracion de VRAM) |
| Tipos de cuantizacion | IQ2_S, IQ3_XXS, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M, Q6_K, Q8_0, LoRA, mmproj-BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mmproj BF16, LoRA |
| Tamano del repo | 287,8 GB |
| Libreria | gguf (llama.cpp) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token (A3B). Incluye capacidad multimodal de vision mediante un proyector mmproj en BF16 de 0,90 GB. La receta Vector aplicada en el repack separa la tabla PLE (Positional-Layer Embeddings) a la RAM del sistema, lo que permite reducir significativamente la VRAM necesaria para el tronco del modelo. La model card menciona soporte de MTP (Multi-Token Prediction), que actua como mecanismo de decodificacion especulativa nativa y se activa por defecto si el tronco lo soporta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El sufijo "Cyber" indica un ajuste orientado a tareas de ciberseguridad, pero los detalles del proceso de ajuste no estan disponibles. El repack omite el Q4_K_M de archivo unico (duplica al de dos shards) y el fichero imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de hasta 262.144 tokens.
- Capacidad multimodal de vision (image-text-to-text) mediante el proyector mmproj BF16.
- Razonamiento multi-paso y comportamiento de agente autonomo con uso de herramientas: la prueba documentada muestra 218 mensajes y 152 llamadas a herramientas en una sesion de auditoria de seguridad.
- Analisis de codigo fuente, auditoria de seguridad, formulacion y verificacion de hipotesis tecnicas.
- Soporte de MTP (Multi-Token Prediction) para decodificacion especulativa.
- Compatibilidad con API OpenAI en `http://localhost:8080/v1` mediante llama.cpp.
- Soporte de LoRA mediante `--lora`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Auditoria de seguridad asistida: el modelo puede analizar codigo fuente real, formular hipotesis sobre vulnerabilidades (por ejemplo, evasion de rate limit via X-Forwarded-For) y verificarlas con pruebas empiricas, como se documento en la prueba con IQ3_XXS en L4 24 GB. Es adecuado para exploracion y verificacion acotada con supervision humana.
- Revision de implementaciones criptograficas y de autenticacion: la model card documenta la revision de flujos OAuth/PKCE (authorize, token, refresh, revoke) y la verificacion de generacion de PINs con `crypto/rand` y almacenamiento HMAC-SHA256.
- Agente de codigo en arneses de desarrollo: con 152 llamadas a herramientas en una sesion, el modelo puede integrarse en pipelines de analisis estatico y revision de codigo con contexto de 262K tokens.
- Analisis de documentos extensos con vision: la ventana de 262.144 tokens combinada con mmproj permite procesar repositorios completos y capturas o diagramas en una sola sesion.
- Despliegue en infraestructura de VRAM limitada: los quants GSQ-RCO IQ2_S e IQ3_XXS con tabla PLE en RAM permiten ejecutar el modelo en T4 16 GB y L4 24 GB respectivamente, con contexto de 131.072 a 262.144 tokens.
- Servidor local compatible con OpenAI: `serve.sh` levanta una API en `/v1` con interfaz web en `/`, util para prototipado de aplicaciones conversacionales con vision.
- Investigacion en ciberseguridad ofensiva controlada: la prueba documentada incluye un brute-force contra 900.000 combinaciones de PINs de 6 digitos ejecutado en paralelo a la auditoria de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente una prueba cualitativa de agente de seguridad (2026-12-22) con el quant GSQ-RCO IQ3_XXS en L4 24 GB, contexto 262.144, vision y MTP activos, con los siguientes resultados observados:

| Aspecto | Resultado observado |
|---|---|
| Autonomia | 218 mensajes, 152 llamadas a herramientas, intervencion humana solo para reanudar tras cortes de red |
| Aciertos | Verificacion correcta de proxy confiable (solo localhost), revision solida de OAuth/PKCE |
| Fallos | Bucle de monitoreo (~9 repeticiones por mala interpretacion de `ps`), contradiccion de rate limit sin resolver, abandono de 5 findings de REA sin evidencia |
| Cierre | Sesion terminada a mitad del monitoreo, brute-force en ~46-50% del espacio con cero hits, sin informe final |

## Requisitos de hardware

- VRAM estimada por quant (tronco + mmproj 0,90 GB):
  - IQ2_S: 13,39 GB tronco + 21,76 GB tabla PLE en RAM; T4 16 GB con vision, contexto 131.072 o mas.
  - IQ3_XXS: 15,54 GB tronco + 21,76 GB tabla PLE en RAM; T4 justo con contexto 131.072; L4 24 GB con contexto 262.144.
  - Q4_K_M: 21,37 GB tronco + 11,52 GB tabla PLE en RAM; L4 24 GB con vision, contexto 131.072.
  - Q3_K_M: 28,61 GB tronco (PLE incluida en archivo); L40S 48 GB.
  - IQ4_XS: 31,89 GB tronco (PLE incluida); L40S 48 GB.
  - Q5_K_M: 39,48 GB tronco (PLE incluida); L40S 48 GB.
  - Q6_K: 43,76 GB tronco (PLE incluida); L40S 48 GB justo / A100.
  - Q8_0: 45,01 GB tronco + 14,23 GB tabla PLE en RAM; A100 80 GB.
- RAM del sistema: ~32 GiB requeridos por la tabla PLE de los quants GSQ-RCO.
- GPUs recomendadas: T4 16 GB (IQ2_S), L4 24 GB (IQ3_XXS, Q4_K_M), L40S 48 GB (Q3_K_M a Q6_K), A100 80 GB (Q8_0).
- No cabe en GPUs consumer de gama media; los quants mas pequenos requieren al menos 16 GB de VRAM mas 32 GiB de RAM.
- Opciones de despliegue: llama.cpp runtime b13267 CUDA 12.8 precompilado, script `serve.sh` con arranque adaptativo, API compatible OpenAI en `http://localhost:8080/v1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThowiLabs/Qwen4-35B-A3B-Cyber-repack | 35B totales (~3B activos) | hasta 262.144 | Apache 2.0 | GGUF en HF |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | 35B totales (~3B activos) | no disponible | no disponible | GGUF en HF |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | 35B totales (~3B activos) | 262.144 | no disponible | GGUF en HF |

Los tres modelos comparten la misma base Qwen4-35B-A3B; el repack de ThowiLabs agrega la receta Vector (tabla PLE en RAM), el mmproj BF16 de vision, el runtime precompilado y `serve.sh`. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: la prueba documentada muestra que el modelo puede abandonar hallazgos sin evidencia (5 findings de REA dejados de lado asumiendo que "probablemente no eran criticos") y oscilar entre hipotesis sin cerrarlas con pruebas concluyentes.
- Bucles de agente: se documenta un bucle de monitoreo con ~9 repeticiones de la misma comprobacion por mala interpretacion de la salida de `ps`.
- Falta de cierre: la sesion de prueba termino a mitad del monitoreo sin informe final.
- No apto para auditoria autonoma sin supervision de principio a fin segun el propio veredicto de la model card; se recomienda uso con un humano revisando.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo depende del quant y de la VRAM disponible (131.072 en T4, 262.144 en L4 con IQ3_XXS).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los quants originales tienen licencias no disponibles en la informacion proporcionada, lo que conviene verificar antes de produccion.
- Requiere ~32 GiB de RAM del sistema para la tabla PLE de los quants GSQ-RCO, lo que anade un requisito de infraestructura no evidente en la VRAM.
- El repack omite el Q4_K_M de archivo unico y el fichero imatrix; quien necesite esas variantes debe acudir a los repositorios originales.

## Enlaces

- Hugging Face: https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-Cyber-repack
- Modelo base (quants Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (receta Vector): https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
