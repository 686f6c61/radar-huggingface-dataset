# qingblue-ai/qb-spatial-pipe

## Resumen

`qb-spatial-pipe` es un paquete publicado por qingblue-ai (QingBlue) bajo licencia Apache-2.0 que combina una gramática GBNF de 33 líneas para decodificación restringida (`Spatial-IR v1.0`) con un microkernel en Rust sin dependencias externas que exporta tres funciones C-ABI de verificación y renderizado. No es un modelo de lenguaje entrenado con pesos: es un componente de infraestructura para pipelines de agentes que generan geometría paramétrica 3D, con una `cdylib` compilada de menos de 350 KB.

El problema que aborda es la generación de ensamblajes CAD, layouts arquitectónicos o escenas espaciales por parte de LLM y agentes multimodales, donde la generación libre de código produce errores de sintaxis, requiere runtimes CAD pesados o depende de WebGL, que no está disponible en entornos headless o móviles. La propuesta es triple: gramática GBNF para garantizar salida sintácticamente válida durante el decoding con `llama.cpp`, verificación de mallas watertight y colisiones por AABB en CPU, y un rasterizador software de cuatro vistas con SSAO-lite sin GPU.

Su relevancia actual es acotada pero concreta: permite cerrar el bucle de un agente espacial (generar IR restringido, validar la malla, renderizar una vista previa) sin dependencias de red, GPU ni crates externos, lo que facilita auditoría y despliegue en entornos restringidos. El repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y no se ha publicado información sobre benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: gramática GBNF (33 líneas) más microkernel Rust C-ABI (`qb_spatial_core.rs`, 468 líneas) |
| Parametros totales | No aplica (no hay pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del LLM que consuma la gramática) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuye código fuente Rust y archivo de gramática `spatial_ir.gbnf` |

## Arquitectura y entrenamiento

El paquete no incluye un modelo entrenado ni datos de entrenamiento. Se compone de dos piezas técnicas. La primera es `spatial_ir.gbnf`, una gramática de 33 líneas para decodificación restringida con `llama.cpp --grammar-file` que define tres modos: cortocircuito no espacial (`@skip_spatial`), bloque paramétrico completo (`@spatial ... @end`) y transacciones de edición incremental ancladas por hash (`@spatial_tx ... @end_tx`). La segunda es `qb_spatial_core.rs`, un microkernel Rust que usa exclusivamente `std` (cero crates externos), compila con `rustc --edition 2021 --crate-type cdylib -C opt-level=3` y exporta tres funciones `extern "C"` deterministas.

Las tres funciones son: `qb_spatial_inspect_mesh`, que verifica paridad de half-edges dirigidos `(fwd, rev)` y devuelve ocho métricas `f64` (volumen con signo, área de superficie, aristas non-manifold, aristas de contorno, triángulos degenerados, min_z, max_z y número de partes distintas), con límites de 262.144 vértices y 524.288 triángulos; `qb_spatial_check_part_collisions`, que resta una tolerancia `allow_touch_eps` por eje antes de calcular el IoU 3D de AABB con umbral `1e-5`, hasta 4.096 partes; y `qb_spatial_render_quad_depth_ssao`, un rasterizador software de cuatro vistas ortográficas (Front, Right, Top e Isométrica con `yaw = 45°` y `pitch = 35.264°`) sobre buffer `RGBA8`, con Z-buffer en `f64`, sombreado SSAO-lite branchless de 4 vecinos, siluetas de tinta por salto de profundidad y resaltado de parte focal. La decodificación restringida es la innovación destacable: elimina errores de sintaxis en la salida del LLM en lugar de corregirlos a posteriori.

## Capacidades

- Decodificación restringida de IR espacial mediante gramática GBNF, con garantía de cero errores de sintaxis durante el decoding en `llama.cpp`.
- Cortocircuito rápido para consultas no espaciales mediante la directiva `@skip_spatial`.
- Edición incremental de escenas mediante transacciones ancladas por hash (`@spatial_tx ... @end_tx`).
- Verificación de mallas watertight: paridad de half-edges, detección de aristas non-manifold, aristas de contorno y triángulos degenerados.
- Cálculo de volumen con signo, área de superficie y rango vertical (min_z, max_z) de la malla.
- Auditoría de colisiones entre partes mediante IoU de AABB 3D con tolerancia de contacto ajustable (`allow_touch_eps`).
- Renderizado software de cuatro vistas ortográficas (Front, Right, Top, Isométrica) sin GPU.
- Sombreado SSAO-lite branchless de 4 vecinos, siluetas por salto de profundidad y resaltado de parte focal.
- Invocación mediante FFI cero-copia desde Python (`ctypes`), C, C++ o Rust.
- Soporte de agentes y razonamiento multi-paso a través del LLM anfitrión que consuma la gramática; el paquete en sí no razona.
- Capacidades multilingües: documentación en inglés y chino; no aplica al componente, que no procesa lenguaje natural.

## Casos de uso

- Generación de ensamblajes CAD por agentes: un LLM emite bloques `@spatial ... @end` restringidos por `spatial_ir.gbnf` y el microkernel valida watertightness y colisiones antes de aceptar la escena, evitando geometría inválida en el pipeline.
- Edición incremental de escenas existentes: las transacciones `@spatial_tx ... @end_tx` ancladas por hash permiten modificar partes concretas sin regenerar toda la escena, lo que reduce tokens y errores acumulados en conversaciones largas.
- Previsualización en entornos headless: `qb_spatial_render_quad_depth_ssao` produce una imagen `RGBA8` de cuatro vistas sin GPU ni WebGL, adecuada para servidores CI, contenedores o dispositivos móviles donde no hay contexto gráfico.
- Auditoría geométrica en pipelines de CI/CD: `qb_spatial_inspect_mesh` devuelve métricas deterministas (volumen, área, aristas non-manifold, triángulos degenerados) que se pueden usar como aserciones automáticas sobre los artefactos generados.
- Detección de interferencias en layouts arquitectónicos: `qb_spatial_check_part_collisions` con tolerancia de contacto configurable permite distinguir contactos permitidos (por ejemplo, 0,05 mm) de solapamientos reales entre partes.
- Integración en herramientas de escritorio o móviles con FFI: la `cdylib` de menos de 350 KB y cero dependencias externas se carga vía `ctypes` o C-ABI en aplicaciones donde no es viable distribuir un runtime CAD completo.
- Filtrado de consultas no espaciales: la directiva `@skip_spatial` permite que el agente descarte rápidamente turnos que no requieren geometría, evitando coste de verificación y renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el renderizado y la verificación son 100 % CPU.
- GPU: no se requiere ninguna GPU. El rasterizador es software puro con Z-buffer en `f64`.
- CPU: cualquier CPU con soporte de punto flotante de doble precisión; el coste dominante es el rasterizado de hasta 512×512 píxeles por vista y la verificación de hasta 524.288 triángulos.
- Memoria: depende del tamaño de la malla y del buffer de salida; un render de 512×512 `RGBA8` ocupa 1 MiB de buffer más las estructuras internas.
- Compilación: `rustc --edition 2021 --crate-type cdylib -C opt-level=3`, menos de un segundo según la model card, con salida inferior a 350 KB.
- Despliegue: carga directa como biblioteca compartida (`libqb_spatial_core.so` en Linux, `.dylib` en macOS) desde Python `ctypes`, C, C++ o Rust. No hay integración documentada con vLLM, Ollama ni TGI; la gramática se usa con `llama.cpp --grammar-file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo de lenguaje y no se han identificado alternativas comparables en la información proporcionada. Como referencia funcional, la verificación de mallas watertight y el renderizado software se cubren habitualmente con bibliotecas como trimesh, Open3D o Blender, pero no se dispone de datos comparativos publicados en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni geometría por sí mismo; necesita un LLM anfitrión que emita el IR restringido.
- La verificación de colisiones se basa en AABB 3D, no en geometría exacta, por lo que puede producir falsos positivos o negativos en partes con formas no convexas.
- El rasterizador es un SSAO-lite de 4 vecinos y siluetas por salto de profundidad; no es un render fotorrealista ni sustituye a un motor gráfico.
- Límites duros: 262.144 vértices, 524.288 triángulos y 4.096 partes; las mallas mayores devuelven el código de error `-2`.
- La documentación y las etiquetas cubren inglés y chino; no hay traducción al castellano.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales documentadas, pero conviene revisar `NOTICE` y `CITATION.cff`.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face y fue creado y actualizado el 2026-12-23; no hay evidencia de adopción ni de mantenimiento continuado.
- La model card no documenta pruebas de estrés, cobertura de casos límite ni benchmarks de rendimiento; el código debe auditarse antes de usarlo en producción.
- El contenido de la model card se ha tratado como datos de referencia del autor; no se ha verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/qb-spatial-pipe
- ModelScope: https://modelscope.cn/models/qingblue-ai/qb-spatial-pipe
- GitHub: https://github.com/qingblue-ai/qb-spatial-pipe
- Portal QingBlue: https://qing.blue/models/qb-spatial-pipe/
- Organización en ModelScope: https://www.modelscope.cn/organization/qingblue-ai
