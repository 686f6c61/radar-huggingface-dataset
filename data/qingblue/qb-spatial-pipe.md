# qingblue/qb-spatial-pipe

## Resumen

`qb-spatial-pipe` (v1.2) es un proyecto publicado por el autor qingblue (marca QingBlue) bajo licencia Apache-2.0 que se presenta como un "microkernel de variedades 3D en Rust puro sin dependencias externas", acompañado de una gramática de decodificación restringida `spatial_ir.gbnf` de 33 líneas y un rasterizador software en CPU (`SSAO-Lite`) capaz de generar vistas de planos de ingeniería en cuatro proyecciones (frontal, derecha, superior e isométrica) sin GPU.

Aunque el repositorio de Hugging Face está etiquetado como `text-generation`, el contenido de la model card describe una herramienta de infraestructura para agentes de modelado espacial y CAD, no un modelo de lenguaje con pesos publicados. El propósito declarado es servir de capa intermedia que valide y renderice la salida de modelos generativos (por ejemplo, un modelo Qwen de 35B con 512K de contexto que el autor enlaza en ModelScope) mediante decodificación restringida con gramática GBNF y comprobaciones topológicas de malla (manifold/watertight) antes de producir planos.

Su relevancia radica en proponer un enfoque determinista y sin dependencias para el pipeline de generación de geometría 3D asistida por LLM: compilación en un segundo con `rustc`, frontera C-ABI con límites duros de memoria (`num_verts <= 262.144`, `num_tris <= 524.288`) y renderizado CPU que evita fallos en contenedores sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: microkernel geométrico en Rust con gramática GBNF de decodificación restringida (`spatial_ir.gbnf`, 33 líneas) y rasterizador software `SSAO-Lite` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) segun los tags de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica: el repositorio contiene código fuente Rust y una gramática GBNF, no pesos de modelo |

## Arquitectura y entrenamiento

El proyecto no describe una red neuronal ni un proceso de entrenamiento. Se compone de tres piezas: (1) una gramática GBNF de 33 líneas (`spatial_ir.gbnf`) que restringe la decodificación de un LLM para que emita un lenguaje intermedio espacial (`Spatial-IR`) sintácticamente válido; (2) un microkernel en Rust puro, sin crates externos, que interpreta ese IR y construye una malla 3D con comprobación de malla cerrada mediante estructura de medio-borde dirigida (half-edge); y (3) un rasterizador software en CPU con precisión `f64` que produce cuatro vistas (frontal, derecha, superior e isométrica) con oclusión ambiental aproximada (`SSAO-Lite`) y sin ramificaciones por píxel.

La frontera C-ABI impone límites duros de memoria: rechaza peticiones con `num_verts > 262.144` o `num_tris > 524.288` devolviendo el código `-2`. La compilación se realiza con un único `rustc` en aproximadamente un segundo, y la CLI en Python (`qb_spatial_cli.py`) automatiza compilación, validación de la frontera C-ABI y generación del plano en formato PPM (`blueprint_4view.ppm`).

## Capacidades

- Decodificación restringida de salida de LLM mediante gramática GBNF de 33 líneas para el lenguaje `Spatial-IR`.
- Validación topológica de mallas 3D (comprobación de malla cerrada con estructura de medio-borde dirigida).
- Renderizado software en CPU de cuatro vistas ortográficas e isométricas con `SSAO-Lite`.
- Ejecución sin GPU ni dependencias externas: compilación con `rustc` en un solo archivo.
- Protección de memoria en la frontera C-ABI con límites explícitos de vértices y triángulos.
- Integración con agentes: los tags incluyen `agent`, `cad` y `spatial-ir`, orientados a pipelines de generación de geometría asistida por LLM.
- CLI de un solo comando (`python3 qb_spatial_cli.py demo`) que compila, valida y renderiza.
- Soporte documental en chino e inglés (`README.md` y `README_EN.md`).

## Casos de uso

- Generación de planos de ingeniería en servidores sin GPU: el rasterizador software en CPU permite producir las cuatro vistas (`blueprint_4view.ppm`) en contenedores sin drivers gráficos, evitando los fallos de WebGL headless con Chromium.
- Validación de salidas de LLM para CAD: la gramática GBNF de 33 líneas fuerza al modelo a emitir `Spatial-IR` sintácticamente válido, y la comprobación de malla cerrada descarta geometrías no maniﬁestas antes de llegar al usuario.
- Agentes de modelado 3D multi-paso: los tags `agent` y `spatial-ir` indican que el proyecto está pensado para que un agente genere, valide y renderice iterativamente geometría sin salir del bucle de herramientas.
- Integración en pipelines de CI/CD de herramientas CAD: la compilación con `rustc` en un segundo y la ausencia de crates externos facilitan incluir el microkernel como paso de verificación reproducible.
- Servicio de renderizado bajo demanda en entornos restringidos: la frontera C-ABI con límites duros (`num_verts <= 262.144`, `num_tris <= 524.288`) acota el consumo de memoria por petición y evita desbordamientos.
- Prototipado educativo de rasterización: el código `SSAO-Lite` en CPU con `f64` sirve como referencia didáctica de oclusión ambiental aproximada y proyecciones ortográficas sin dependencias.
- Sustitución ligera de kernels CAD pesados (OCCT, etc.) en escenarios donde solo se requiere validación topológica y vistas de plano, no operaciones booleanas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye una tabla comparativa cualitativa frente a "generación libre de OpenSCAD/Three.js", "kernels CAD C++ pesados (OCCT)" y "capturas WebGL headless en navegador", sin cifras de rendimiento medidas.

## Requisitos de hardware

- VRAM: no aplica; el rasterizador y el microkernel se ejecutan íntegramente en CPU.
- GPU recomendadas: ninguna; el proyecto se describe explícitamente como "sin GPU" y orientado a contenedores sin drivers gráficos.
- Cabe en cualquier máquina con `rustc` y Python 3; el límite práctico lo marca la memoria RAM consumida por la malla, acotada por la frontera C-ABI a 262.144 vértices y 524.288 triángulos.
- Opciones de despliegue: compilación directa con `rustc` (un solo archivo, ~1 segundo) y ejecución vía `python3 qb_spatial_cli.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; la model card solo afirma que la compilación tarda aproximadamente un segundo y que la generación del plano se realiza en un único comando.

## Comparativa con modelos similares

| Criterio | `qb-spatial-pipe` (v1.2) | Generación libre OpenSCAD / Three.js | Kernel CAD C++ pesado (OCCT, etc.) | Captura WebGL headless |
|---|---|---|---|---|
| Dependencias externas | 0 crates; compilación con `rustc` en ~1 s | Node/browser o GUI pesada | Cadena de decenas de MB; compilación de decenas de minutos | Chromium + driver GPU |
| Validez sintáctica y topológica | Gramática GBNF de 33 líneas + comprobación de malla cerrada con medio-borde | Errores de paréntesis y mallas no maniﬁestas frecuentes | Sin capa de muestreo restringido para LLM | Sin validación de topología |
| Renderizado sin GPU | Rasterizador CPU `f64`, 4 vistas, `SSAO-Lite` | No renderiza directamente en servidor | Requiere pipeline de render externo | Falla en contenedores sin GPU |
| Seguridad de memoria en C-ABI | Límites duros: `num_verts <= 262.144`, `num_tris <= 524.288`; rechazo con `-2` | Excepciones en tiempo de ejecución del script | Punteros crudos, riesgo de segfault | Desbordamiento de VRAM |
| Experiencia de uso | `python3 qb_spatial_cli.py demo` compila, valida y genera el plano | Configuración manual en varios pasos | Proyecto CMake complejo | Requiere Xvfb/EGL |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- El repositorio está etiquetado como `text-generation` en Hugging Face, pero no contiene pesos de modelo; quien espere un LLM descargable encontrará código Rust y una gramática GBNF.
- Descargas y likes en Hugging Face son 0 en el momento de la consulta; el proyecto es muy reciente (creado el 2026-12-13) y no cuenta con validación de la comunidad.
- La model card está redactada principalmente en chino; la documentación en inglés existe (`README_EN.md`) pero no se ha podido verificar su contenido.
- La afirmación de "cero dependencias" se refiere a crates de Rust; la CLI requiere Python 3 y el flujo de trabajo presupone `rustc` instalado.
- El renderizado `SSAO-Lite` es una aproximación de oclusión ambiental, no una solución de iluminación global; los planos generados son adecuados para revisión estructural, no para presentación fotorrealista.
- Los límites duros de la frontera C-ABI (262.144 vértices, 524.288 triángulos) implican que mallas de alta densidad deben simplificarse antes de pasar por el pipeline.
- No hay información sobre sesgos, alucinación ni comportamiento multilingüe del modelo asociado (`Qwen4-35B-A3B-ZeroSpine-512K`), que se enlaza pero no se documenta en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo enlazado en ModelScope si se va a combinar con este pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue/qb-spatial-pipe
- GitHub: https://github.com/qingblue-ai/qb-spatial-pipe
- ModelScope: https://modelscope.cn/models/qingblue-ai/qb-spatial-pipe
- Modelo asociado en ModelScope (`Qwen4-35B-A3B-ZeroSpine-512K`): https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Sitio del autor: https://qing.blue
- Perfil del autor en GitHub: https://github.com/qingblue-ai
