# Snapkitty/sovereign-hypervisor-sdk

## Resumen

El repositorio `Snapkitty/sovereign-hypervisor-sdk`, publicado por el autor Snapkitty en Hugging Face, no contiene un modelo de lenguaje ni pesos entrenados. Se trata de un paquete de definiciones de API y documentación del denominado Sovereign Hypervisor SDK, una plataforma de virtualización para ARM64 EL2 que incluye una capa de hypervisor, una descripción de un acelerador hardware (ORTHO-32-T) y lo que el autor llama un "kernel AGI" verificado formalmente en Idris 2. El repositorio se etiqueta con `hardware`, `c` y `arm64`, y su pipeline no está definido.

El contenido público se limita a stubs en TypeScript y documentación; según la propia model card, la implementación (backend Node, máquina virtual 6502, traductor NASM a ARM64, RTL del chip y kernel) reside en un repositorio privado y solo se libera bajo licencia de pago. Por tanto, no es evaluable como modelo de IA: no hay parámetros, no hay contexto, no hay datos de entrenamiento ni benchmarks.

La relevancia de esta ficha es principalmente descriptiva y de advertencia: permite a desarrolladores e investigadores identificar rápidamente que el artefacto no es un modelo desplegable y que su licencia (SnapKitty Tri-License, con componentes BSL-1.1, AGPL-3.0 y MPL-2.0 según los badges) impone restricciones comerciales y de renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; plataforma de hypervisor ARM64 EL2 con stubs de API (TypeScript) y descripción de acelerador ORTHO-32-T |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (badges BSL-1.1, AGPL-3.0 y MPL-2.0; uso comercial requiere licencia de pago) |
| Formato de pesos | no disponible (no hay pesos; solo código fuente TypeScript/C y documentación) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. La documentación describe tres capas: (1) ORTHO-32-T, un supuesto acelerador con ISA RISC de 32 bits, pipeline de 5 etapas, 8 registros tensoriales y tiles INT8 de 4×4, con un contrato de 768 ciclos para una GEMM 4×4×4; (2) un hypervisor ARM64 EL2 con una VM 6502 de 64 KB, un puente de traducción NASM x86_64 a ARM64 y una cadena de confianza WORM; y (3) un "kernel AGI" en Idris 2 con cinco axiomas verificados en tiempo de compilación.

Las afirmaciones de verificación formal se apoyan en un DOI de Zenodo (10.5281/zenodo.21268911) que menciona 78 teoremas en Lean 4. No se proporcionan datasets, número de tokens, ni procesos de RLHF/DPO, porque el artefacto no es un modelo entrenado. La implementación real no es pública, por lo que ninguna de estas afirmaciones es reproducible a partir del repositorio.

## Capacidades

- No ofrece generación de texto, razonamiento, código, matemáticas ni visión: no hay modelo.
- Expone stubs de API en TypeScript: `mailboxWrite`, `translateNasm`, `status`, `gemmTile`, `timingContract` y `verifyClaim`.
- No soporta tool calling ni function calling en el sentido de un LLM; los stubs son interfaces sin implementación.
- No soporta agentes ni razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- Capacidad especial declarada (no verificable): kernel con axiomas de seguridad en Idris 2 y cadena WORM sellada con Ed25519 y Blake3.

## Casos de uso

- Evaluación de licencias: inspeccionar los términos de la SnapKitty Tri-License antes de integrar cualquier componente en un producto comercial.
- Estudio de interfaces: usar los stubs TypeScript como referencia de una API hipotética de hypervisor y acelerador tensorial.
- Docencia sobre verificación formal: analizar el enfoque de axiomas en Idris 2 descrito, siempre con la cautela de que la implementación no es pública.
- Investigación de mercado: contrastar las afirmaciones de rendimiento determinista del ORTHO-32-T con alternativas reales como Intel AMX.
- Auditoría de repositorios: identificar artefactos de Hugging Face que no son modelos y evitar incluirlos en pipelines de inferencia.
- Prototipado de integración: escribir código contra los stubs para planificar una futura integración, sabiendo que no ejecutarán lógica real sin licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita un contrato de 768 ciclos para una GEMM 4×4×4 y 9 ciclos por tile, pero son afirmaciones del autor sin datos reproducibles ni comparativas medidas.

## Requisitos de hardware

- VRAM estimada: no aplica; no hay modelo que cargar en GPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El autor menciona un servicio en el puerto 8788 en modo compatibilidad y un objetivo EL2 que requiere un endpoint conectado.
- Latencia y throughput: no disponibles; las cifras de ciclos son declaraciones del autor no verificadas.

## Comparativa con modelos similares

| Criterio | sovereign-hypervisor-sdk | Modelo LLM open source típico (p. ej. Llama) | Framework de virtualización (p. ej. KVM/Xen) |
|---|---|---|---|
| Naturaleza | Stubs de API y documentación | Pesos y código de inferencia | Software de virtualización |
| Parámetros | no disponible (no aplica) | Miles de millones | no aplica |
| Contexto | no disponible | Decenas de miles de tokens | no aplica |
| Licencia | Tri-license con pago para uso comercial | Comunitaria con restricciones variables | GPL/LGPL |
| Disponibilidad | Solo API pública; implementación privada | Pesos descargables | Código abierto |

No existe un modelo comparable en la misma categoría porque el artefacto no es un modelo de IA.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para inferencia, generación ni evaluación de calidad.
- La implementación está detrás de un paywall; los stubs no ejecutan lógica funcional.
- Las afirmaciones de verificación formal y rendimiento determinista no son reproducibles desde el repositorio público.
- La licencia Tri-License mezcla BSL-1.1, AGPL-3.0 y MPL-2.0 y exige licencia comercial para productos propietarios; el uso comercial sin licencia puede infringir los términos.
- Riesgo de confusión: las etiquetas de Hugging Face pueden llevar a incluirlo por error en catálogos de modelos.
- No hay datos de sesgos, alucinación ni idioma porque no hay modelo; cualquier expectativa en ese sentido es infundada.
- La fecha de creación indicada (2026-09-03) es posterior a la actual, lo que sugiere metadatos inconsistentes que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-hypervisor-sdk
- Repositorio fuente: https://github.com/SNAPKITTYWEST/sovereign-hypervisor-sdk
- Licencia: https://huggingface.co/Snapkitty/sovereign-hypervisor-sdk/blob/main/LICENSE
- Página de licencia del autor: https://snapkittywest.dev/license
- DOI Zenodo citado: 10.5281/zenodo.21268911
- Contacto de licencias: licensing@snapkittywest.dev
- Contacto comercial: A.parr@belespritdaccord.uk
