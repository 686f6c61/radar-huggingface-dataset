# WaveCut/Neutrino-2-NInfer-all

## Resumen

Neutrino-2-NInfer-all es un artefacto cuantizado en formato NInfer v4 del modelo Neutrino-2, desarrollado por Fermion Research a partir de su cuantizacion de Inkling 2 Mini (Thinking Machines). Lo publica el usuario WaveCut como adaptacion para NInfer-all, un fork del motor de inferencia NInfer; el artefacto no es compatible con NInfer upstream.

El modelo emplea una arquitectura de transformer con bucles (looped transformer) y mezcla de expertos (MoE): 24 capas almacenadas que se ejecutan como 48 visitas, con las capas centrales repetidas tres veces usando los mismos pesos pero con claves, valores e historiales de convolucion propios en cada visita. Incluye torre de vision y un borrador DSpark para decodificacion especulativa, lo que habilita tareas image-text-to-text, razonamiento, tool calling y generacion de codigo en once idiomas.

Su relevancia practica radica en el peso: un unico fichero `.ninfer` de 5.39 GiB (5,785,750,272 bytes) que, segun la model card, permite ejecutar el modelo completo con 32.768 tokens de contexto en una GPU de 8 GB de VRAM, gracias a una cuantizacion mixta de 1 a 5 bits por peso con codigos trellis y escalas FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas almacenadas ejecutadas como 48 visitas) |
| Parametros totales | no disponible |
| Parametros activos | 8 de 128 expertos enrutados por capa y por token (total de parametros activos: no disponible) |
| Longitud de contexto | 32.768 tokens (segun la model card, en GPU de 8 GB) |
| Tipos de cuantizacion | 1, 1.25, 1.5, 1.75 y 2 bits por peso en expertos (codigos trellis, escala FP16 por fila); 4 o 5 bits en proyecciones de atencion (escala FP16 por 128 o 64 pesos); NF4, NF3, trellis y BF16 en tabla de tokens y head (200.058 filas); Q8_0 en torre de vision y drafter DSpark; FP32 en router, convoluciones, normas y controladores de bucle |
| Idiomas soportados | en, zh, de, es, fr, ja, ru, sw, te, th, bn (11 idiomas) |
| Licencia | fermion-community-license-1.1 (pesos); Apache 2.0 para torre de vision y drafter |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4); 1 fichero de 5,785,750,272 bytes con 1.614 objetos |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles y mezcla de expertos. Consta de 24 capas almacenadas que se ejecutan en 48 visitas; las capas centrales se visitan tres veces compartiendo pesos, pero manteniendo claves, valores e historiales de convolucion independientes por visita. Cada capa dispone de 128 expertos enrutados de los que se activan 8 por token, y cada experto tiene su propio ancho de cuantizacion (entre 1 y 2 bits por peso). El artefacto conserva los codigos y escalas originales de Neutrino-2 tal como los almacena Fermion Research, y anade la torre de vision de Inkling 2 Mini y el drafter DSpark para decodificacion especulativa.

La cuantizacion combina representaciones heterogeneas: codigos trellis con escala FP16 por fila en los expertos, codigos de coma flotante normal de 4 o 5 bits con escala por cada 128 o 64 pesos en las proyecciones de atencion (algunas con un producto FP32 de bajo rango), y FP32 exacto en router, convoluciones, tablas de distancia, normas, escalas y controladores de bucle. Ademas, se aplica una rotacion en la entrada de cada matriz (signos, bloques Walsh-Hadamard y mezcla, en FP32). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en once idiomas: ingles, chino, aleman, espanol, frances, japones, ruso, suajili, telugu, tailandes y bengali.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion y compresion de codigo.
- Vision y procesamiento image-text-to-text: la torre de vision heredada de Inkling 2 Mini acepta imagenes como entrada junto con texto.
- Tool calling y function calling.
- Soporte para flujos de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante el drafter DSpark, incluido en el artefacto.
- Modo de razonamiento tipo thinking (la model card menciona capacidades de reasoning, sin detallar la implementacion de etiquetas think).

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre 11 idiomas y 32.768 tokens de contexto, lo que permite mantener conversaciones multi-turno largas con historial de cliente y documentacion de soporte en una GPU de 8 GB.
- Asistentes sobre imagenes de documentos: con la torre de vision integrada, puede extraer campos de facturas, tickets o formularios escaneados y responder preguntas sobre ellos, desplegandose en hardware de consumo o de gama media.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y su tamano reducido (5.39 GiB) permiten integrarlo como componente de autocompletado, revision o generacion de pruebas en entornos con recursos limitados.
- Agentes automatizados con varias herramientas: el modelo puede encadenar llamadas a funciones (busqueda, calculo, APIs) para tareas como automatizacion de correo o clasificacion y respuesta de tickets.
- Procesamiento documental en lote con requisitos de privacidad: al caber en una GPU de 8 GB, se puede ejecutar en servidor local o en el borde sin depender de servicios en la nube, procesando documentos en espanol, chino o telugu.
- Investigacion en cuantizacion extrema: el artefacto sirve como referencia para estudiar el impacto de cuantizar expertos a 1-2 bits y comparar la calidad frente al modelo base en tareas de razonamiento y codigo.
- Asistencia en idiomas de bajos recursos: el soporte de suajili, telugu, tailandes y bengali lo hace util para proyectos de acceso a informacion en estas lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB permiten ejecutar el modelo completo con 32.768 tokens de contexto, segun la model card.
- GPU recomendadas: no se especifican modelos concretos. El autor publica imagenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y una variante `cuda12.9` para Pascal y Volta.
- Compatibilidad con GPU de consumo: si, cabe en GPU de 8 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master`), release `2026-12-26.18` o posterior, mediante binarios de GitHub Releases o la imagen Docker. NInfer upstream no soporta este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neutrino-2-NInfer-all (este) | no disponible (MoE, 8/128 expertos activos) | 32.768 tokens | fermion-community-license-1.1 | NInfer-all unicamente | Cuantizacion 1-5 bits, vision y drafter incluidos |
| FermionResearch/Neutrino-2 | no disponible | no disponible | fermion-community-license-1.11 | Hugging Face | Modelo base sin cuantizar; formatos y requisitos no disponibles |
| Thinking Machines Inkling-2-Mini | no disponible | no disponible | Apache 2.0 (vision y drafter) | Hugging Face | Modelo origen de la torre de vision y el drafter DSpark |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Formato y motor propietarios: el artefacto solo funciona en NInfer-all; no es compatible con NInfer upstream ni, presumiblemente, con vLLM, llama.cpp, Ollama o TGI (no confirmado).
- Requiere release `2026-12-26.18` o posterior del motor.
- La cuantizacion de 1 a 2 bits en expertos y de 4-5 bits en atencion puede degradar la calidad frente al modelo base; no hay benchmarks publicados que cuantifiquen la perdida.
- Licencia restrictiva: uso privado, investigacion y docencia gratuitos; empresas con menos de 1 millon de USD de ingresos y financiacion deben registrar el uso comercial; por encima de ese umbral se requiere licencia comercial de Fermion Research.
- Prohibido usar el modelo o sus salidas para entrenar otro modelo de lenguaje.
- NInfer-all no tiene afiliacion con Fermion Research; el soporte depende del mantenedor del fork.
- Riesgo de alucinacion no evaluado por el autor en la informacion disponible.
- Idiomas: no se detalla el nivel de calidad por idioma; los idiomas de bajos recursos pueden tener rendimiento inferior.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Neutrino-2-NInfer-all
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo origen (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Registro de uso comercial: https://fermionresearch.com/phonon/register
- Contacto del autor: https://selit.ski/#contact
