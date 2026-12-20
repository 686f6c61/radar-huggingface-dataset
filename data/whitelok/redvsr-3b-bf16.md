# whitelok/redvsr-3b-bf16

## Resumen

RedVSR-3B BF16 es un checkpoint de restauracion de video e imagen publicado por el usuario whitelok en Hugging Face, empaquetado en precision BF16. No es un modelo de lenguaje, sino un modelo de difusion para video-to-video (restauracion, superresolucion y mejora de calidad) derivado de SeedVR2-3B de ByteDance-Seed, pasando por el checkpoint intermedio KDCCAI/redvsr-3b. El repositorio redistribuye cuatro ficheros safetensors (DiT, VAE y dos embeddings de condicionamiento) sin recuantizar, renombrar ni reentrenar.

El interes practico del paquete es que agrupa en un unico repositorio los pesos en BF16 listos para cargar en un runtime compatible con los nombres de tensor y el esquema de condicionamiento de RedVSR, con trazabilidad de procedencia (SHA-256 verificado frente a la fuente). Es relevante porque las variantes INT8 y BF16 quedan separadas en repositorios distintos y porque la documentacion deja constancia explicita de que los pesos no son identicos al checkpoint original de ByteDance: 212 de 635 tensores del DiT difieren respecto a SeedVR2-3B redondeado a BF16.

El modelo tiene aproximadamente 3.000 millones de parametros (3B), segun la nomenclatura del propio checkpoint y de su upstream. No se dispone de datos sobre longitud de contexto, idiomas ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con autoencoder de video (VAE); modelo de restauracion video-to-video |
| Parametros totales | ~3B (segun nomenclatura del checkpoint y del upstream SeedVR2-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 (este repositorio); existe un paquete INT8 separado en whitelok/redvsr-3b-int8 |
| Idiomas soportados | no disponible |
| Licencia | seedvr2-apache-2.0-only (Apache-2.0 para los componentes SeedVR2; sin concesion adicional para los cambios RedVSR) |
| Formato de pesos | safetensors (4 ficheros: dit.safetensors, vae.safetensors, pos_emb.safetensors, neg_emb.safetensors) |

## Arquitectura y entrenamiento

El paquete contiene un transformer de difusion (DiT) con 635 tensores en BF16 en `dit.safetensors`, un autoencoder de video con 250 tensores BF16 en `vae.safetensors`, y dos embeddings de condicionamiento (`pos_emb.safetensors` y `neg_emb.safetensors`) que aportan la senal positiva y negativa del proceso de difusion. El repositorio solo contiene parametros: requiere una implementacion de inferencia compatible con los nombres de tensor y el layout de condicionamiento de RedVSR.

La cadena de procedencia documentada es: ByteDance-Seed/SeedVR2-3B como modelo original, Comfy-Org/SeedVR2 (variante 3B) como referencia upstream comun, y KDCCAI/redvsr-3b como checkpoint inmediato del que se copiaron los ficheros byte a byte con verificacion SHA-256. La model card de origen no documenta los pasos intermedios entre SeedVR2 y RedVSR, por lo que no se conoce el proceso de ajuste ni los datos de entrenamiento empleados. Tampoco se dispone de informacion sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas concretas de decodificacion o atencion.

## Capacidades

- Restauracion de video: mejora de calidad, eliminacion de artefactos y superresolucion sobre secuencias de video (pipeline video-to-video).
- Restauracion de imagen: el propio autor etiqueta el modelo como image-restoration y super-resolution, por lo que admite fotogramas individuales.
- Condicionamiento positivo y negativo: los embeddings separados permiten guiar la generacion en ambos sentidos, algo habitual en difusion para controlar el resultado.
- Ejecucion en BF16: precision completa en punto flotante de 16 bits, orientada a maxima fidelidad numerica frente a la variante INT8.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling, agentes ni capacidades multilingues en el sentido de un LLM.
- No se documentan capacidades de vision-lenguaje, audio ni modo de razonamiento explicito.

## Casos de uso

- Restauracion de archivo audiovisual: aplicar el modelo a grabaciones antiguas o degradadas para reducir ruido, compresion y artefactos de escaneo, usando el pipeline video-to-video con los cuatro ficheros cargados en un runtime compatible con RedVSR.
- Superresolucion de video para distribucion: reescalar material de baja resolucion a resoluciones mayores antes de publicarlo, aprovechando el VAE de video y el DiT en BF16 para preservar detalle fino.
- Limpieza de material rodado con camaras de baja calidad: corregir artefactos de compresion y ruido de sensor en secuencias completas, verificando manualmente texturas y rotulos pequenos por el riesgo de alteracion.
- Postproduccion de imagen fija: restaurar fotografias o fotogramas clave (por ejemplo, para impresion o catalogacion) mediante la faceta image-restoration del modelo.
- Preprocesado para pipelines de vision por computador: mejorar la calidad de videos de entrada antes de pasarlos a modelos de deteccion, segmentacion o reconocimiento, reduciendo falsos negativos debidos a baja resolucion.
- Evaluacion comparativa de cuantizacion: usar este repositorio BF16 como referencia de fidelidad frente al paquete INT8 (whitelok/redvsr-3b-int8) para medir la perdida de calidad introducida por la cuantizacion en un caso de restauracion concreto.
- Integracion en flujos tipo ComfyUI: al proceder de la familia SeedVR2/Comfy-Org, el paquete encaja en entornos de nodos de difusion que carguen checkpoints con nombres de tensor RedVSR, siempre que el loader lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de ~3B en BF16 ocupa aproximadamente 6 GB solo en pesos, a lo que hay que sumar el VAE, los embeddings y las activaciones de difusion, que en video pueden ser considerables.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cabria esperar ejecucion en GPU de datacenter (A100, H100) y en GPU de consumo de gama alta con VRAM suficiente, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; el repo ocupa 7,3 GB en disco, lo que sugiere que los pesos BF16 mas ficheros auxiliares pueden cargarse en tarjetas de 12-16 GB o superiores, aunque las activaciones de video son el factor limitante real y no se documentan.
- Opciones de despliegue: no se especifican frameworks oficiales. Se requiere un loader compatible con los nombres de tensor RedVSR y el layout de condicionamiento; no hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedVSR-3B BF16 (este) | ~3B | no disponible | Restauracion video/imagen, video-to-video | seedvr2-apache-2.0-only (con caveats) | Hugging Face, 4 safetensors BF16 |
| SeedVR2-3B (ByteDance-Seed) | ~3B | no disponible | Restauracion video/imagen | Apache-2.0 | Hugging Face |
| Comfy-Org/SeedVR2 (3B) | ~3B | no disponible | Restauracion video/imagen | Apache-2.0 | Hugging Face |
| KDCCAI/redvsr-3b | ~3B | no disponible | Restauracion video/imagen | no disponible | Hugging Face |
| whitelok/redvsr-3b-int8 | ~3B | no disponible | Restauracion video/imagen | seedvr2-apache-2.0-only | Hugging Face, cuantizacion INT8 |

La diferencia clave entre el paquete BF16 y el INT8 es la precision de los pesos y el contrato de runtime (el INT8 tiene estructura de directorios y requisitos propios). Frente a SeedVR2-3B original, el checkpoint RedVSR no es identico: 212 de 635 tensores del DiT difieren tras redondear el original a BF16, mientras que el VAE y ambos embeddings coinciden.

## Limitaciones y advertencias

- La restauracion puede alterar texturas, rotulos pequenos y movimiento; el autor recomienda comparar el resultado con el original antes de confiar en detalles finos.
- Los pesos no son equivalentes al checkpoint original de ByteDance: se detectaron diferencias en 212 de 635 tensores del DiT respecto a SeedVR2-3B redondeado a BF16.
- La model card de KDCCAI no documenta los pasos intermedios entre SeedVR2 y RedVSR, por lo que el origen exacto de los cambios no es verificable.
- Licencia: la Apache-2.0 cubre los componentes SeedVR2, pero el snapshot de KDCCAI no aporta licencia separada para los cambios RedVSR y este repositorio no concede derechos adicionales. Antes de redistribuir o usar comercialmente hay que confirmar los terminos con los titulares de derechos.
- El repositorio contiene solo parametros: sin una implementacion de inferencia compatible con los nombres de tensor y el layout de condicionamiento RedVSR, los ficheros no son utilizables directamente.
- No hay informacion sobre sesgos, idiomas, longitud de contexto ni comportamiento en dominios concretos, al no tratarse de un modelo de lenguaje.
- No se publican benchmarks ni metricas de calidad objetivas (PSNR, SSIM, LPIPS u otras), por lo que la evaluacion de calidad debe hacerse empiricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/whitelok/redvsr-3b-bf16
- Variante INT8: https://huggingface.co/whitelok/redvsr-3b-int8
- Notas de conversion: https://huggingface.co/whitelok/redvsr-3b-bf16/blob/main/CONVERSION.md
- Procedencia: https://huggingface.co/whitelok/redvsr-3b-bf16/blob/main/PROVENANCE.json
- Aviso legal (NOTICE): https://huggingface.co/whitelok/redvsr-3b-bf16/blob/main/NOTICE
- Licencia: https://huggingface.co/whitelok/redvsr-3b-bf16/blob/main/LICENSE
- Checkpoint intermedio: https://huggingface.co/KDCCAI/redvsr-3b
- Upstream Comfy-Org/SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2
- Modelo original ByteDance-Seed/SeedVR2-3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Proyecto SeedVR (GitHub): https://github.com/ByteDance-Seed/SeedVR
