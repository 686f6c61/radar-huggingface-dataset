# wrongnebula/hullyeah-micro-models

## Resumen

Hullyeah Micro-Models es una colección de cinco micro-MLPs cuantizados a `int8` desarrollados por wrongnebula y publicados bajo licencia MIT. No se trata de un modelo de lenguaje, sino de un conjunto de redes neuronales minúsculas (5.112 bytes en total) compiladas directamente dentro de Hullyeah (`hullyeah-3d`), una herramienta de procesamiento de mallas 3D escrita en Rust puro (1,0 MB) y compilada también a WebAssembly (903 KB). Cada micro-modelo sustituye una heurística geométrica manual o una búsqueda por fuerza bruta dentro de una etapa concreta del pipeline de geometría 3D: descomposición convexa, desplegado UV, corte de costuras UV, decimación QEM y horneado de oclusión ambiental.

La relevancia de esta publicación es doble. Por un lado, demuestra que es viable destilar oráculos geométricos exactos (o trazado de rayos a 64 muestras por píxel) en redes de menos de 1,5 KB que se ejecutan en microsegundos sobre CPU y WASM, sin GPU ni dependencias externas, con resultados bit-exactos en `aarch64` (NEON), `x86_64` (AVX2/SSE4.1) y `wasm32`. Por otro, ofrece mejoras medibles frente a las heurísticas que reemplaza: hasta 3,9 veces más velocidad en descomposición convexa, +6,4 puntos porcentuales de cobertura UV o reducción del 26,2 % en la deriva de volumen durante la decimación.

El entrenamiento se realizó offline sobre mallas procedurales Forma estrictamente disjuntas (semillas 10000..10300) y se evaluó sobre 1.000 mallas de test reservadas (semillas 0..1000). El repo de Hugging Face ocupa 0,0 GB y no incluye pipeline declarado ni idiomas, ya que no es un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Micro-MLP (perceptrón multicapa minúsculo) por cada una de las 5 etapas; cuantización `int8` |
| Parametros totales | 5.112 bytes en total para los 5 modelos (1.248 B, 1.468 B, 748 B, 796 B y 852 B respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entradas de 12 a 16 características geométricas por muestra) |
| Tipos de cuantizacion | `int8` (cuantización entera de 8 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (compilados además dentro del binario Rust/WASM de Hullyeah) |

## Arquitectura y entrenamiento

Cada uno de los cinco modelos es un micro-MLP independiente que consume un vector de entre 12 y 16 características geométricas de coste O(T) u O(F) y produce una puntuación escalar: un score de calidad de plano de corte (2-ply lookahead), una predicción de cobertura UV para 12 configuraciones, una probabilidad de costura UV vía sigmoide, un multiplicador de coste QEM en el rango [0,22, 7,39] o una calibración de oclusión ambiental SDF. Todos están cuantizados a `int8` y compilados dentro del binario, lo que elimina dependencias externas y permite ejecución determinista y bit-exacta en CPU y WASM.

El entrenamiento es por destilación offline desde oráculos exactos: para el scorer de planos de corte, 69.020 planos etiquetados en 1.922 grupos oracle 2-ply disjuntos; para el scorer de costuras, 158.403 aristas etiquetadas en 400 mallas disjuntas; para el multiplicador QEM, 52.689 aristas multi-etapa en 224 mallas disjuntas. Las mallas de entrenamiento (semillas 10000..10300) y de test (semillas 0..1000) son estrictamente disjuntas para evitar fuga de información. No se menciona uso de RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Puntuación de planos de corte para descomposición convexa aproximada (ACD) con lookahead 2-ply en ~15 µs, a partir de 16 características de plano.
- Selección de estrategia UV por malla: predice cobertura esperada para 12 configuraciones UV (BSSF, BAF, BLSF, ContactBl y mezcla aprendida de costuras).
- Puntuación de costura UV por arista: probabilidad de corte en [0,1] a partir de 12 características locales de la variedad.
- Multiplicador de coste QEM para decimación con preservación de características (bordes afilados, siluetas, volumen).
- Calibración de oclusión ambiental multi-cono SDF a partir de 16 características invariantes a rotación.
- Ejecución sin GPU, sin dependencias externas, con salidas bit-exactas en `aarch64`, `x86_64` y `wasm32`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Generación de colisionadores para motores de física (MuJoCo, Isaac Sim, Unreal, Unity, Godot): el scorer de planos de corte permite que el descomponedor convexo evalúe solo los Top-K planos candidatos con clipping y Quickhull exactos, reduciendo el tiempo de 44,4 s a 10,1 s en 1.000 mallas y mejorando la concavidad media del 18,36 % al 15,90 %.
- Desplegado UV automatizado en pipelines de escaneo 3D y CAD: el controlador de estrategia UV elige la configuración de atlas adecuada por malla, elevando la cobertura media del 60,7 % al 67,1 % en las 1.000 mallas de test, con mejora en las 10 familias geométricas evaluadas.
- Corte de costuras UV en piezas mecánicas con roscas y superficies curvas: el scorer por arista alcanza un 88,4 % de precisión (F1 = 0,786) y mejora hasta +17,4 puntos porcentuales la cobertura UV en tornillos roscados, donde los umbrales de ángulo diedro puros fallan.
- Decimación con preservación de características para LODs agresivos: el multiplicador QEM reduce los picos de error de Hausdorff máximo un 15,4 % (2,16 % a 1,82 %) y la deriva de volumen un 26,2 % (3,88 % a 2,86 %) a LOD 120, útil en pipelines de assets para videojuegos y simulaciones.
- Horneado de oclusión ambiental en tiempo real sobre WebAssembly: el calibrador SDF-AO corrige la deriva sistemática del AO axial de 4 taps frente al trazado de rayos Monte Carlo de 64 spp, permitiendo AO de calidad en visores web sin GPU.
- Procesamiento de mallas en el navegador o en dispositivos de borde: al compilarse a WASM de 903 KB y ejecutarse en microsegundos, el conjunto encaja en herramientas de edición 3D headless, plugins de CAD o robots que necesiten condicionar mallas en tiempo real sin acelerador gráfico.
- Integración en cadenas de robótica y escaneo: el condicionador de mallas Hullyeah puede ejecutarse en `aarch64` con NEON para preprocesar mallas de sensores en el propio robot antes de la planificación de colisiones.

## Benchmarks y rendimiento

| Modelo / etapa | Métrica | Resultado |
|---|---|---|
| `hull_split_scorer_int8` | Aceleración media (1.000 mallas) | 3,9× (44,4 s → 10,1 s) |
| `hull_split_scorer_int8` | Aceleración P95 | 12,6× |
| `hull_split_scorer_int8` | Concavidad media | 18,36 % → 15,90 % |
| `hull_split_scorer_int8` | Val Top-4 recall / regret medio | 70,6 % / 0,0227 |
| `uv_strategy_controller_int8` | Cobertura UV media | 60,7 % → 67,1 % (+6,4 pp) |
| `uv_strategy_controller_int8` | Familias geométricas mejoradas | 10/10 |
| `uv_strategy_controller_int8` | Val Top-2 captura del oráculo de 12 configs | 97,04 % |
| `uv_edge_seam_scorer_int8` | Precisión / F1 en 158.403 aristas | 88,4 % / 0,786 |
| `uv_edge_seam_scorer_int8` | Mejora cobertura UV en tornillos | hasta +17,4 pp |
| `qem_feature_multiplier_int8` | Hausdorff máximo a LOD 120 | 2,16 % → 1,82 % (−15,4 %) |
| `qem_feature_multiplier_int8` | Deriva de volumen a LOD 120 | 3,88 % → 2,86 % (−26,2 %) |
| `qem_feature_multiplier_int8` | Pearson val / Spearman etapa | 0,9351 / 0,8887 (QEM vanilla: 0,7867) |
| `sdf_ao_calibrator_int8` | Métricas frente a oráculo 64-spp | no disponible en la información proporcionada |

## Requisitos de hardware

- VRAM: no requiere GPU; los cinco modelos suman 5.112 bytes y se ejecutan en CPU o WASM.
- GPU recomendadas: ninguna; el diseño es explícitamente zero-GPU.
- Cabe en cualquier CPU consumer, microcontrolador o entorno WASM; el binario anfitrión Hullyeah ocupa 1,0 MB en Rust y 903 KB en WebAssembly.
- Opciones de despliegue: binario Rust nativo (`aarch64` con NEON, `x86_64` con AVX2/SSE4.1) o módulo WASM (`wasm32`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~15 µs por evaluación del scorer de planos de corte; el resto de etapas opera en microsegundos según la model card. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hullyeah Micro-Models | 5 micro-MLPs `int8` para geometría 3D | 5.112 B totales | No aplica | MIT | Hugging Face + compilado en Hullyeah |
| Heurísticas geométricas manuales (QEM vanilla, umbrales de diedro, AO axial 4 taps) | Algoritmos deterministas | N/A | N/A | Variable | Estándar en la industria |
| Oráculos exactos (Quickhull + clipping, Monte Carlo 64 spp) | Búsqueda/trazado exacto | N/A | N/A | Variable | Implementaciones de referencia |
| Modelos de lenguaje open source | Transformer generativo | Miles de millones de parámetros | Miles de tokens | Variable | Hugging Face |

No se dispone de otros conjuntos de micro-MLPs geométricos comparables publicados en la información proporcionada; la comparación natural es contra las heurísticas y oráculos que estos modelos sustituyen.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso fuera del procesamiento geométrico de mallas carece de sentido.
- Los modelos están destilados de oráculos sobre mallas procedurales Forma; su generalización a mallas reales de escaneo, CAD orgánico o topologías atípicas no está cuantificada en la información disponible.
- El scorer de planos de corte tiene un Val Top-4 recall del 70,6 %, lo que implica que en aproximadamente un 30 % de los casos el plano óptimo puede quedar fuera del Top-4 evaluado exactamente.
- El scorer de costuras UV presenta un F1 de 0,786, con falsos positivos y negativos que pueden fragmentar superficies suaves o dejar costuras mal colocadas.
- El calibrador SDF-AO no reporta métricas numéricas frente al oráculo de 64 spp en la información proporcionada, por lo que su ganancia real no es verificable.
- El repo de Hugging Face tiene 0 descargas y 1 like, lo que sugiere poca validación externa; conviene auditar los pesos antes de usarlos en producción.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; el autor no ofrece soporte ni compromiso de mantenimiento.
- Dependencia del ecosistema Hullyeah: los modelos están pensados para compilarse dentro de esa herramienta, y su uso aislado requeriría extraer los pesos safetensors y reimplementar el preprocesado de características.

## Enlaces

- Hugging Face: https://huggingface.co/wrongnebula/hullyeah-micro-models
- Repositorio Hullyeah (`hullyeah-3d`): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
