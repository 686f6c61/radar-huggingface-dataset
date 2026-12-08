# Swight5/Moonburst-CTX-Sovereign-1.1

## Resumen

Moonburst CTX Sovereign 1.1 es un paquete multimodal de pesos publicado por Swight5 (Chuck Lee) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de componentes sobre varios modelos base de Qwen: Qwen4-35B-A3B, su variante Strata y Qwen3-Omni-30B-A3B-Instruct. El autor lo presenta como un "bundle" de razonamiento multimodal, verificacion y memoria espacial 3D, distribuido en formato MLX para Apple Silicon y GGUF para la tabla de lookup PLE.

El paquete combina un "Ultra Brain" basado en Qwen4-35B-A3B (con un archivo Strata de 28,08 GB, un GGUF PLE de 11,52 GB, modulos de vision, MTP y Loop), modulos GRPO propios entrenados sobre trazas de MathVista y MMMU-Pro, y un nucleo quirurgico "Neon v4" que incluye puentes DoRA multimodales, cabezas de deteccion y geometria extraidas de Molmo3-8B, RF-DETR y TRELLIS.2, ademas de un motor de reconstruccion 3D incremental en Python.

Es relevante ahora porque ejemplifica una tendencia de "model merging" y ensamblaje de componentes con adaptadores DoRA y verificadores GRPO, pero conviene tratarlo con cautela: el repositorio tiene 0 descargas y 0 likes, el autor declara cifras auditadas solo en evaluaciones internas y parte de los modelos base referenciados (Qwen4-35B-A3B) no son verificables publicamente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje multimodal sobre Qwen4-35B-A3B (MoE) y Qwen3-Omni-30B-A3B; adaptadores DoRA, verificador GRPO y modulos espaciales/3D |
| Parametros totales | 20.480.395.008 (20,48 mil millones, segun safetensors del repo) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B es MoE con 3B activos segun su nomenclatura, pero el paquete no detalla el reparto final) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (PLE GGUF, adaptadores q4), BF16 (capa de recuperacion rank-384), FP16 (modulo de profundidad), Strata (formato propietario del autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, .strata (formato propio), MLX |

## Arquitectura y entrenamiento

El paquete no entrena un transformer unico, sino que compone capas y adaptadores sobre modelos Qwen. El "Ultra Brain" se apoya en Qwen4-35B-A3B en formato Strata (28,08 GB, con una fidelidad declarada del 97,62 % de coincidencia exacta next-token frente a BF16 y una deriva KL de 0,0134), mas un GGUF PLE de 11,52 GB que actua como tabla de lookup N-gram offloadable a SSD. Se anaden modulos de vision (893 MB), MTP (375 MB) y Loop (147 MB en safetensors).

Sobre Qwen3-Omni-30B-A3B se aplica una capa de recuperacion de cuantizacion rank-384 en BF16 (SVD mas feedback en vivo), con un MSE declarado de 1,29e-08 frente a 3,78e-07 en Q4. El verificador GRPO se entrena sobre trazas reales de MathVista y MMMU-Pro con splits disjuntos (n=410 retenidos). El nucleo Neon v4 incluye un puente multimodal DoRA (r=64, alpha=128, beta_kl=0,05) anclado por KL, y modulos espaciales extraidos quirurgicamente de Molmo3-8B, RF-DETR-large y TRELLIS.2-4B, adaptados con DoRA. El modulo de profundidad metrica y pose 6-DoF esta implementado en FP16 MLX nativo para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto, imagen) sobre la base Qwen4 y Qwen3-Omni.
- Verificacion de evidencia visual mediante un verificador GRPO entrenado sobre MathVista y MMMU-Pro.
- Razonamiento matematico y de tipo STEM apoyado en las trazas de entrenamiento del verificador.
- Deteccion de objetos y geometria espacial mediante cabezas extraidas de RF-DETR y Molmo3.
- Reconstruccion 3D incremental de habitaciones con exportacion a glTF 2.0 binario (.glb) y memoria semantica espacial.
- Estimacion de profundidad metrica y pose 6-DoF en tiempo real (0,967 ms p95 en Apple Silicon Metal a 256x256).
- Decodificacion 3D con decoder sparse O-Voxel derivado de TRELLIS.2-4B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; el verificador GRPO sugiere un bucle de verificacion, pero no se documenta como agente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Verificacion de respuestas visuales en pipelines de QA multimodal: el verificador GRPO (precision 70,80 %, recall 66,12 %, F1 0,6838) puede actuar como segunda etapa que filtra respuestas generadas por el modelo principal antes de servirlas al usuario.
- Reconstruccion 3D de interiores para inventario o robotica: el motor `live_3d_world.py` permite generar incrementalmente mallas de voxeles y exportarlas a `.glb`, util para gemelos digitales de habitaciones o planificacion de navegacion.
- Captura de profundidad metrica y pose en dispositivos Apple Silicon: el modulo FP16 MLX a 0,967 ms p95 habilita aplicaciones de realidad aumentada o escaneo en tiempo real en Mac con GPU integrada.
- Deteccion de objetos en imagenes aereas o industriales: la cabeza RF-DETR adaptada con DoRA puede integrarse en pipelines de vision por computador donde se requiera deteccion con licencia permisiva.
- Prototipado de asistentes multimodales en local para desarrolladores con Mac: el empaquetado MLX y GGUF permite ejecutar el paquete sin depender de infraestructura cloud, util para demos y evaluacion interna.
- Investigacion sobre cuantizacion y recuperacion de fidelidad: la capa rank-384 BF16 y el formato Strata sirven como referencia para estudiar perdida de calidad en cuantizacion de modelos MoE multimodales.
- Generacion de activos 3D a partir de imagen: el decoder O-Voxel derivado de TRELLIS.2 puede emplearse para prototipos de modelado 3D asistido.

## Benchmarks y rendimiento

Datos declarados por el autor en su model card (evaluaciones internas, no verificadas de forma independiente):

| Evaluacion / componente | Ambito | Resultado declarado |
|---|---|---:|
| Recuperacion rank-384 BF16 de Qwen3-Omni-30B-A3B | Activaciones held-out (MSE Q4 3,78e-07) | 1,29e-08 MSE (-96,58 % vs Q4, cos 0,999976) |
| Verificador GRPO de evidencia visual | Trazas disjuntas MathVista + MMMU-Pro (n=410) | Verify 81,95 % · Bal 77,35 % · Prec 70,80 % · Rec 66,12 % · F1 0,6838 |
| Puente multimodal DoRA Qwen 4 | 187 decisiones visuales held-out (beta_kl=0,05) | 143/187 (76,5 %), norma dW 81,548 |
| Profundidad metrica + pose 6-DoF (FP16 MLX) | Apple Silicon Metal (256x256, p95) | 0,967 ms/frame |
| Fidelidad del pack Qwen4-35B-A3B Ultra | Auditoria upstream Strata de 36 prompts / 5.760 tokens | 97,62 % coincidencia exacta next-token (KL 0,0134) |

No se han publicado resultados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 41,1 GB; el Ultra Brain Strata son 28,08 GB y el GGUF PLE 11,52 GB, por lo que se necesita al menos 48 GB de memoria unificada para cargar el paquete completo en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M3 Max, M4 Max, M2/M3 Ultra) por el uso de MLX; en GPU NVIDIA no se documenta soporte nativo del formato Strata.
- Cabe en GPU consumer: parcialmente; las piezas GGUF (11,52 GB) y los adaptadores safetensors pueden cargarse en GPUs de 16-24 GB (RTX 4090, RTX 3090) mediante llama.cpp, pero el Strata de 28 GB no tiene ruta de ejecucion documentada fuera de MLX.
- Opciones de despliegue: MLX (libreria declarada), llama.cpp/Ollama para el GGUF PLE, Python para el motor 3D. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: solo se reporta 0,967 ms p95 por frame para el modulo de profundidad a 256x256; no hay datos de throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moonburst CTX Sovereign 1.1 | 20,48 B (repo safetensors) | No disponible | Apache 2.0 | 0 descargas, 0 likes | Ensamblaje multimodal con modulos propios |
| Qwen3-Omni-30B-A3B-Instruct | 30 B MoE (3 B activos) | No disponible | Apache 2.0 | Publico en HF | Modelo base oficial de Alibaba |
| Qwen4-35B-A3B | 35 B MoE (3 B activos) | No disponible | No disponible | Referenciado como base | Modelo base citado por el autor |
| Molmo3-8B | 8 B | No disponible | Apache 2.0 | Publico en HF | Donante del conector geometrico |

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; no hay validacion independiente de las cifras declaradas.
- Las cifras de benchmark son evaluaciones internas del autor sobre splits propios; no equivalen a resultados en benchmarks publicos estandar.
- El formato `.strata` es propietario y solo se ejecuta con MLX; no hay soporte documentado en vLLM, TGI o llama.cpp para el Ultra Brain completo.
- El paquete referencia modelos base (Qwen4-35B-A3B, Qwen4-35B-A3B-Strata) cuya existencia publica no se puede confirmar en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; el verificador GRPO solo cubre evidencia visual y su recall es del 66,12 %, por lo que deja pasar falsos negativos.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento de los modulos propios.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- La licencia Apache 2.0 es permisiva para uso comercial, pero el autor excluye explicitamente donantes no comerciales (CC-BY-NC, AGPL) y advierte de que no se envian tensores de esos modelos; conviene revisar `THIRD_PARTY_NOTICES.txt` antes de redistribuir.
- El modulo de profundidad y el motor 3D dependen de Apple Silicon Metal; no hay ruta CUDA documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Sovereign-1.1
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base Qwen4-35B-A3B (referenciado): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Strata (referenciada): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Donante Molmo3-8B: https://huggingface.co/allenai/Molmo3-8B
- Donante RF-DETR-large: https://huggingface.co/Roboflow/rf-detr-large
- Donante TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
