# Snapkitty/nvidia-stack

## Resumen

Snapkitty/nvidia-stack no es un modelo de lenguaje, sino un repositorio de código publicado en Hugging Face bajo la etiqueta `custom` que se presenta como una pila de computación GPU reconstruida por ingeniería inversa. El autor, Snapkitty, lo describe como una cadena completa que abarca desde operaciones tensoriales de alto nivel (layouts CuTe, PyTorch) hasta el conjunto de instrucciones PTX/SASS, la microarquitectura de los Tensor Cores y MFMA, y las señales de hardware, con soporte declarado para NVIDIA, AMD (gfx942), x86-64 y circuitos cuánticos.

El contenido incluye simuladores en Rust de layouts CuTe, del ISA SASS (HMMA/LDG/STG) y de unidades MAC de Tensor Core; kernels HIP/rocwmma y CUDA para GEMM con MFMA de 16x16 y para atención paginada con gestor de block table; especificaciones lógicas en Datalog/Souffle del esquema de PagedAttention; ensamblador AMDGPU para gfx942 con evitación de conflictos de banco LDS mediante XOR swizzle; y módulos de Mamba-2 SSD en CUDA/HIP/PyTorch.

Es relevante ahora por su enfoque en cómputo "soberano" y por la combinación poco habitual de especificación lógica formal (Datalog) con implementación física (HIP/CUDA) para el KV cache paginado, además de por su licencia BSL-1.1 con restricción de uso comercial. No obstante, no contiene pesos de ningún modelo ni información sobre parámetros, contexto o idiomas, por lo que no debe evaluarse como un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pila de simulación y kernels GPU (CuTe layouts, SASS ISA, Tensor Core/MFMA, PagedAttention, Mamba-2 SSD) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSL-1.1 (Business Source License 1.1); el repositorio incluye además un archivo LICENSE-AGPL con AGPL-3.0 |
| Formato de pesos | no disponible (el repositorio contiene código fuente Rust, Python, C++, CUDA/HIP, ensamblador y Datalog; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura descrita es una especificación lógica en Datalog (Souffle) para el KV cache de PagedAttention, con tablas `root_table`, `block_table_entry`, `virtual_token`, `swapped_block` y `resolved_kv_address`, restricciones de integridad de alineamiento, límites y refcount, y reglas que resuelven direcciones físicas tanto en la ruta GPU como en la de swap a CPU. Sobre esa especificación se implementa en HIP/CUDA un `BlockAllocator` con lista libre LIFO sin bloqueos mediante operaciones atómicas, un `PagedAttentionManager` con CRUD de block table, prefix caching y lógica de swap, una función de dispositivo `resolve_kv_address` y un kernel de atención que lee del KV cache paginado, con un benchmark de fragmentación sobre carga de trabajo ShareGPT.

En paralelo, el repositorio incluye simuladores en Rust de layouts CuTe, del ISA SASS y de unidades MAC de Tensor Core con modelo de pipeline y reloj; kernels GEMM en HIP/rocwmma con MFMA de 16x16 multi-wave y memoria compartida; ensamblador gfx942 con staging LDS ping-pong y XOR swizzle para evitar conflictos de banco; módulos de Mamba-2 SSD (selective scan) en CUDA, HIP y PyTorch; y componentes cuánticos (QIR, verificador de tipos lineales, patrón Clifford+T). No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni proceso de ajuste, porque no es un modelo entrenado.

## Capacidades

- Simulación de layouts CuTe para mapeo de coordenadas tensor-memoria.
- Modelado del ISA SASS con instrucciones HMMA, LDG y STG.
- Simulación de unidades MAC de Tensor Core con pipeline y reloj, y orquestador de pila con medición de tiempos.
- Kernels GEMM HIP/rocwmma con MFMA 16x16, multi-wave y memoria compartida.
- Gestión de KV cache paginado: block allocator sin bloqueos, block table CRUD, prefix caching y swap CPU/GPU.
- Kernel de atención con lectura de KV cache paginado y benchmark de fragmentación sobre ShareGPT.
- Especificación formal en Datalog/Souffle con restricciones de integridad y resolución de direcciones.
- Ensamblador AMDGPU gfx942 con staging LDS y XOR swizzle para conflictos de banco.
- Mamba-2 SSD selective scan en CUDA, HIP y PyTorch.
- Componentes cuánticos: lowering QIR, verificador de tipos lineales, builder de circuitos y reescritura Clifford+T.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación sobre PagedAttention: usar la especificación Datalog y el gestor de block table como referencia para estudiar la resolución de direcciones del KV cache y validar invariantes de refcount y alineamiento.
- Desarrollo de kernels de atención en AMD: adaptar el kernel HIP de `paged_attention.cu` y el ensamblador gfx942 con XOR swizzle como base para optimizar atención paginada en MI300 (gfx942).
- Docencia de microarquitectura GPU: emplear los simuladores Rust de SASS y Tensor Core para ilustrar el ciclo de una instrucción HMMA y el comportamiento del pipeline sin necesidad de hardware.
- Prototipado de GEMM con MFMA: partir del kernel HIP/rocwmma de 16x16 para construir multiplicaciones de matrices optimizadas en ROCm con fragment loads y `mfma_sync`.
- Benchmarking de fragmentación de memoria: reutilizar el benchmark sobre carga ShareGPT para medir fragmentación del KV cache bajo distintos patrones de secuencias y políticas de asignación.
- Verificación formal de software de sistemas: tomar el esquema Souffle como ejemplo de especificación lógica ejecutable con restricciones de integridad aplicada a estructuras de memoria GPU.
- Exploración de Mamba-2: usar los módulos SSD en CUDA/HIP/PyTorch como referencia de implementación del selective scan con gating SiLU.
- Experimentación cuántica: emplear el lowering QIR y el verificador de tipos lineales para probar transformaciones Clifford+T y comprobaciones de no-clonación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un benchmark de fragmentación sobre carga ShareGPT, pero no aporta cifras de latencia, throughput ni ocupación.

## Requisitos de hardware

- No aplica VRAM para pesos de modelo: el repositorio no contiene pesos.
- Los kernels HIP apuntan a AMD gfx942 (MI300) y gfx90a; los kernels CUDA mencionan SM_86 (RTX 30xx/A-series) para WMMA.
- El ensamblador MFMA está escrito para gfx942 y gfx90a, por lo que requiere GPUs AMD CDNA2/CDNA3 para ejecutarse.
- Los simuladores en Rust y los módulos PyTorch de Mamba-2 pueden ejecutarse en CPU, aunque sin aceleración representativa.
- Opciones de despliegue: compilación directa con hipcc/rocwmma, nvcc y toolchain Rust; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| Snapkitty/nvidia-stack | Pila de simulación y kernels GPU | BSL-1.1 / AGPL-3.0 | PagedAttention, MFMA, SASS, Mamba-2, cuántica | Hugging Face y GitHub (SNAPKITTYWEST) |
| vLLM (PagedAttention) | Motor de inferencia | Apache-2.0 | KV cache paginado en producción | Código abierto |
| FlashAttention | Kernels de atención | BSD-3-Clause | Atención eficiente en memoria | Código abierto |
| ROCm/rocBLAS | Librería de álgebra lineal | MIT | GEMM optimizado en AMD | Código abierto |

La comparación es solo orientativa por categoría técnica: nvidia-stack no es un modelo y no compite en parámetros, contexto ni benchmarks de razonamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La licencia BSL-1.1 restringe el uso comercial sin una "Sovereign Node Key"; la model card indica explícitamente que no es open source. Verificar la cláusula de cambio de fecha y el alcance antes de cualquier uso en producción.
- El repositorio mezcla dos licencias (BSL-1.1 y AGPL-3.0) en archivos distintos, lo que puede generar ambigüedad jurídica sobre qué componentes cubre cada una.
- La model card está truncada en el README disponible y no documenta resultados de validación, cifras de rendimiento ni pruebas de corrección de los kernels.
- Cero descargas y cero likes en el momento de la consulta; sin revisión comunitaria ni auditoría independiente.
- El autor declara ingeniería inversa de la pila de NVIDIA, lo que puede implicar riesgos legales o de cumplimiento de licencias de terceros.
- No hay información sobre sesgos, alucinación ni cobertura idiomática porque no aplica a un modelo generativo.
- Los kernels dependen de hardware específico (gfx942, gfx90a, SM_86); la portabilidad a otras arquitecturas no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/nvidia-stack
- Licencia: https://huggingface.co/Snapkitty/nvidia-stack/blob/main/LICENSE
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/nvidia-stack
- Licencia AGPL en GitHub: https://github.com/SNAPKITTYWEST/nvidia-stack/blob/main/LICENSE-AGPL
- Perfil del autor en GitHub: https://github.com/SNAPKITTYWEST
- Documentación ROCm: https://rocm.docs.and.com/ (referencia citada en la model card como rocm.docs.amd.com)
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit
- Rust: https://www.rust-lang.org/
- Python: https://www.python.org/
