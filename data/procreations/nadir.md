# ProCreations/nadir

## Resumen

Nadir es un modelo pequeno de inferencia en dispositivo (on-device) desarrollado por ProCreations para generar temas oscuros de calidad en sitios web disenados originalmente en modo claro. No es un modelo de lenguaje: es un sistema de vision y prediccion de paletas que, a partir de una captura de la pagina y de caracteristicas de sus elementos, decide que colores aplicar a fondos, texto, bordes e imagenes para obtener un resultado legible y esteticamente coherente, en lugar de un simple filtro de inversion. Se distribuye como extension de Chromium de codigo abierto y se ejecuta integramente en el navegador mediante onnxruntime-web y WASM, sin enviar datos a ningun servidor.

La version 3.0.0 (3 de diciembre de 2026) introduce una arquitectura desacoplada de 10,01 millones de parametros, dividida en dos grafos: un grafo de pagina (`NadirNetV3`, 9,12 M) que predice la paleta global y un grafo de elemento (`ElemNetV3`, 0,89 M) que refina cada componente de la interfaz. Ambos grafos estan cuantizados a int8 por canal con GPTQ, lo que reduce el payload ONNX combinado a 11,31 MB, un 55,1 % menos que la version 2, y rebaja la latencia mediana de inferencia en Chromium WASM de 55,0 ms a 33,0 ms.

El modelo es relevante para desarrolladores de extensiones, herramientas de accesibilidad y sistemas de diseno que necesitan transformar interfaces web en tiempo real con presupuesto de computo minimo y sin dependencia de la nube. Su entrenamiento combina supervision de modelos frontera (Claude Sonnet 5.5 y Haiku 5.5) con temas oscuros humanos nativos y mineria de fallos en renderizado real, lo que lo orienta explicitamente a la calidad visual percibida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer desacoplado de dos grafos (pagina + elemento) con CNN depthwise-separable para miniaturas |
| Parametros totales | 10.012.627 (9,12 M grafo de pagina + 0,89 M grafo de elemento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256 tokens de entrada y hasta 32 imagenes por inferencia (no es contexto de lenguaje) |
| Tipos de cuantizacion | int8 por canal con GPTQ (cobertura 100 %); pesos fp32 de referencia en el repositorio |
| Idiomas soportados | No disponible (modelo de vision y color, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), safetensors en el repositorio |
| Dimensiones internas | Grafo de pagina: d=320, 8 capas, 8 cabezas, ff=3; grafo de elemento: d=352 |
| Entrada de imagen | Miniatura de pagina 32x32; miniatura de elemento 64x64 con recorte de aspecto maxAspect=2.5 |
| Caracteristicas por imagen | 41 en v2, 45 en v3 (incluye darkChrom, ringLight, darkTextOver, overOpaqueImg) |
| Tamano del payload ONNX | 11,31 MB (10,09 MB pagina + 1,22 MB elemento) |
| Tamano del repositorio | 0,5 GB |
| Libreria | onnx, onnxruntime-web |

## Arquitectura y entrenamiento

Nadir v3.0.0 emplea una arquitectura desacoplada de dos redes. El grafo de pagina (`NadirNetV3`) procesa hasta 256 tokens y 32 miniaturas de 32x32 mediante una CNN depthwise-separable y un transformer de 8 capas con anchura 320 y 8 cabezas. Recibe una senal de condicionamiento de tres fuentes (0 = diseno oro de Claude Sonnet 5.5, 1 = diseno de Claude Haiku 5.5, 2 = tema oscuro humano nativo) y se entrena con supervision auxiliar de resumen de paleta (`ctx_aux`), perdida de contraste multicapa con composicion alfa sobre las cuatro superficies principales (texto y SVG), preservacion de elevacion entre superficies y perdida de visibilidad de bordes, con pesos EMA. El grafo de elemento (`ElemNetV3`) parte de un `ctx` congelado y refina decisiones por elemento con 45 caracteristicas de imagen, calibracion de temperatura (T = 1,094) y un sesgo previo de cuatro dimensiones integrado directamente en `head.bias[:4]`.

El entrenamiento utilizo 15.964 paginas: 4.652 disenos oro de Claude Sonnet 5.5, 8.662 disenos de Claude Haiku 5.5 y 2.650 temas oscuros humanos nativos, mas 503 paginas de validacion estrictamente disjuntas por dominio (213 para calibracion, 290 para evaluacion, con 0 solapamiento de dominios registrables verificado tras redirecciones). Se incorporaron 1.544 renderizados reales de Nadir 2.0.1 para minar defectos visuales; 1.388 paginas con fallos se reetiquetaron con disenos oro de Sonnet 5.5 y se sobreponderaron 1,5x. El conjunto de juicios de elementos alcanza 242.558 etiquetas sobre 216.695 elementos unicos de 13.111 paginas, combinando unos 76.000 juicios frontera de Sonnet 5.5 (98,7 % de acuerdo exacto y 100,0 % aceptable en duplicados) y unos 166.600 juicios de cobertura amplia de Haiku 5.5. La cuantizacion GPTQ int8 por canal mantiene una diferencia de color media de 0,000143 frente a fp32 en el grafo de pagina y un 99,90 % de acuerdo de decision en 2.903 elementos retenidos en el grafo de elemento.

## Capacidades

- Prediccion de paleta oscura global a partir de la estructura y el contenido visual de una pagina web.
- Refinamiento por elemento de fondos, texto, bordes, iconos, imagenes y superficies elevadas.
- Recuperacion de iconos dibujados con CSS (barras de menu hamburguesa y chevrons construidos con bordes CSS).
- Matting de cajas blancas alrededor de logotipos mediante flood-fill conectado al borde, preservando texto blanco interior en emblemas de color.
- Elevacion de tintas oscuras cromaticas (azul marino, verde bosque, burdeos) sobre cabeceras oscuras.
- Guarda de afordancias contextual que conserva bordes y separacion de superficies en modales, campos de entrada y botones outline.
- Composicion alfa y preservacion de contraste multicapa sobre texto y SVG.
- Inferencia completamente local en el navegador mediante onnxruntime-web y WASM, sin llamadas de red.
- Integracion lista para usar como extension de Chromium de codigo abierto.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: su dominio es la transformacion visual de paginas.

## Casos de uso

- Extension de modo oscuro para navegador: el modelo se ejecuta en WASM dentro de la pestana y transforma la pagina en cada visita con una latencia mediana de 33 ms, adecuada para renderizado interactivo sin bloquear el hilo principal.
- Accesibilidad visual: usuarios con fotofobia o sensibilidad a la luz pueden aplicar un tema oscuro legible que respeta contraste de texto y preserva imagenes y logotipos, en lugar de invertir colores indiscriminadamente.
- Herramientas de diseno y previsualizacion: equipos de producto pueden generar una propuesta de tema oscuro para un sitio existente y usarla como punto de partida en el sistema de diseno, aprovechando la preservacion de elevacion y bordes.
- Procesamiento por lotes de capturas: dado que acepta hasta 32 miniaturas por inferencia, puede analizar varias secciones o componentes de una pagina en una sola pasada para auditorias de contraste.
- Sistemas de captura de pantalla o lectura: visores de capturas, lectores de articulos y herramientas de documentacion pueden aplicar el tema oscuro sobre contenido estatico sin acceso al DOM original.
- Investigacion en destilacion y vision aplicada: el repositorio incluye scripts de entrenamiento, cuantizacion y renderizado (`training/ext_render.py`) que sirven como referencia para destilar modelos frontera en tareas visuales de bajo coste.
- Extensiones de productividad y navegacion: integracion en clientes de correo web, paneles internos o wikis corporativas que no ofrecen tema oscuro nativo, con la ventaja de que ningun dato de la pagina sale del dispositivo.

## Benchmarks y rendimiento

| Metrica | Nadir 2.0.1 | Nadir v3.0.0 |
|---|---|---|
| Parametros | 16,0 M (14,85 M + 1,15 M) | 10,01 M (9,12 M + 0,89 M) |
| Anchura / profundidad / cabezas | 384 / 8 / 6 (ff=4) | 320 / 8 / 8 (ff=3) + ElemNetV3 (d=352) |
| Payload ONNX distribuido | 25,2 MB (int8 + fp32) | 11,31 MB (10,09 MB + 1,22 MB, int8 GPTQ) |
| Inferencia WASM en Chromium, mediana | 55,0 ms | 33,0 ms |
| Inferencia WASM en Chromium, p95 | 159,0 ms | 82,8 ms |
| Cobertura de cuantizacion | No disponible | 100 % en ambos grafos |
| dE frente a fp32 (grafo de pagina) | No disponible | 0,000143 |
| Acuerdo de decision int8 vs fp32 (elemento) | No disponible | 99,90 % en 2.903 elementos |
| Precision de cabeza de elemento | No disponible | 95,69 % aceptable por profesor, 89,51 % top-1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- Inferencia en navegador: cualquier equipo capaz de ejecutar Chromium con WebAssembly; el payload de 11,31 MB cabe en cache y no requiere GPU dedicada.
- VRAM estimada: no aplica en el modo de despliegue previsto (WASM en CPU); en despliegue ONNX Runtime con GPU, el modelo completo en int8 ocupa del orden de decenas de MB, muy por debajo de 1 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer reciente (RTX 3060 o superior) es sobredimensionada para este modelo. En servidor, A100 o H100 no aportan ventaja frente a CPU para este tamano.
- Cabe en GPU consumer: si, con margen amplio, en cualquier GPU con al menos 1 GB de memoria libre.
- Opciones de despliegue: onnxruntime-web (WASM) en navegador, ONNX Runtime nativo en Python o C++, y la extension de Chromium incluida (`nadir-extension.zip`).
- Latencia observada: 33,0 ms de mediana y 82,8 ms de p95 en Chromium WASM en vivo; el autor no publica throughput agregado.
- Almacenamiento: repositorio de 0,5 GB, aunque el payload de inferencia es de 11,31 MB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| Nadir v3.0.0 | Transformer visual de dos grafos para modo oscuro | 10,01 M | 256 tokens, 32 imagenes | Apache 2.0 | ONNX, WASM, extension Chromium |
| Dark Reader 4.9.135 | Motor heuristico de inversion y filtrado CSS | No aplica (reglas) | DOM completo | Codigo abierto | Extension de navegador |
| Modelos de vision generalistas (p. ej. clasificadores de imagen pequenos) | CNN o ViT de clasificacion | Variable | Variable | Variable | ONNX, TensorFlow, etc. |

La comparacion directa con modelos de lenguaje no procede porque Nadir no genera texto. Frente a Dark Reader, la diferencia es cualitativa: Dark Reader aplica reglas y filtros sobre el DOM, mientras que Nadir predice paletas con supervision de disenos frontera y renderizado real. No se dispone de datos publicos de benchmarks comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un LLM: no genera texto, no razona y no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- La entrada esta limitada a 256 tokens y 32 imagenes por inferencia, por lo que paginas muy grandes o con muchos componentes pueden requerir multiples pasadas o quedar parcialmente cubiertas.
- La calidad depende de la miniatura de 32x32 para la pagina y de 64x64 para el elemento; detalles finos pueden perderse.
- Los sesgos de los disenos oro (generados por modelos frontera) pueden trasladarse a las paletas predichas, favoreciendo ciertos estilos esteticos sobre otros.
- Riesgo de decision erronea en elementos atipicos no representados en el conjunto de entrenamiento, aunque el acuerdo int8/fp32 es del 99,90 %.
- No se declaran idiomas soportados; al operar sobre color y estructura, el rendimiento podria variar en sitios con escrituras no latinas o composiciones RTL no cubiertas en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas de exactitud visual ni de accesibilidad conforme a WCAG.
- El modelo se distribuye como artefacto ONNX y extension; su integracion en produccion exige validacion propia de contraste y de preservacion de marca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/nadir
- Repositorio de la extension: https://github.com/SSHdotCodes/nadir
- Script de renderizado de comparativas: https://huggingface.co/ProCreations/nadir/blob/main/training/ext_render.py
- Demo Paylocity: https://huggingface.co/ProCreations/nadir/resolve/main/demos/v3-paylocity.png
- Demo The Atlantic: https://huggingface.co/ProCreations/nadir/resolve/main/demos/v3-theatlantic.png
- Demo Longdom: https://huggingface.co/ProCreations/nadir/resolve/main/demos/v3-longdom.png
- Demo Geneall: https://huggingface.co/ProCreations/nadir/resolve/main/demos/v3-geneall.png
