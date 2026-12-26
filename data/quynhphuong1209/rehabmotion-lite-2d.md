# quynhphuong1209/RehabMotion-Lite-2D

## Resumen
RehabMotion-Lite-2D es un clasificador ligero de calidad de ejercicios de rehabilitación de hombro y codo a partir de vídeo 2D. Lo desarrolla quynhphuong1209 y se publica en Hugging Face con licencia Apache 2.0, con la etiqueta `research-only`. El modelo no procesa imágenes directamente: toma ventanas de 16 poses 2D ya extraídas (por ejemplo, con MediaPipe convertidas al formato H36M) y calcula 118 características cinemáticas de hombro y codo para clasificar cada ventana como `FAIL`, `NEAR` o `PASS` frente a una referencia de ángulo.

Técnicamente se trata de una regresión logística multinacional con 354 coeficientes y 3 interceptos (2.660 bytes en disco), lo que lo hace notablemente distinto de los modelos transformadores habituales: el coste computacional es despreciable y la inferencia se ejecuta en CPU sin GPU. El caso de uso está acotado a dos ejercicios concretos con etiquetas de referencia en el estudio: el péndulo de Codman y el ejercicio de palo (`pulley`). Además, las características son reentrenables por el usuario para adaptarlo a otros ejercicios de brazo con repeticiones etiquetadas, con AUC de 0,69 a 0,80 en validación sobre personas no vistas.

Su relevancia radica en la combinación de coste mínimo, transparencia total (cada característica tiene nombre y el frame a frame es inspeccionable) y posibilidad de reentrenamiento en el navegador sin subir datos, lo que encaja con escenarios de investigación clínica y prototipado de fisioterapia remota.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística multinacional sobre 118 características cinemáticas de pose 2D (ventanas de 16 poses, muestreo a 5 Hz) |
| Parámetros totales | 354 coeficientes logísticos y 3 interceptos (593 valores almacenados, incluidos 236 de media/escala de características; 2.660 bytes en disco) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 16 poses; a 5 Hz cubre 3,2 s con avance de 4 muestras (0,8 s) |
| Tipos de cuantización | No disponible (tensores F32 nativos; el peso es tan pequeño que no requiere cuantización) |
| Idiomas soportados | Inglés (etiquetas y documentación); el modelo opera sobre coordenadas numéricas, no sobre texto |
| Licencia | Apache 2.0 (nota: la model card indica `research-only`) |
| Formato de pesos | safetensors (F32); se admite también `.npz` para reentrenamiento con `finetune.py` |

## Arquitectura y entrenamiento
El pipeline es de dos etapas: primero se extrae la pose 2D del vídeo (MediaPipe) y se convierte al esquema H36M mediante `mediapipe_to_h36m`; después, cada ventana de 16 poses se reduce a 118 características cinemáticas de hombro y codo (ángulos proyectados, trazado de muñeca, etc.). Sobre esas características, un clasificador de regresión logística multinacional entrenado con etiquetas derivadas de una referencia de vídeo produce la etiqueta `FAIL`, `NEAR` o `PASS`.

No se han publicado detalles sobre composición del dataset de entrenamiento más allá del cohorte de evaluación: 4 pacientes, 8 vídeos únicos y 631 ventanas en validación leave-one-patient-out (LOPO). La model card menciona además una comprobación con datos públicos para reentrenamiento, con AUC de 0,69 a 0,80 sobre personas no vistas en entrenamiento. No consta uso de RLHF ni DPO (no aplica al tipo de modelo). El entrenamiento puede reproducirse íntegramente en el navegador mediante la pestaña Train del Playground, sin subida de datos.

## Capacidades
- Clasificación de calidad de movimiento en tres niveles (`FAIL`, `NEAR`, `PASS`) frente a una referencia de ángulo para los ejercicios de péndulo de Codman y de palo (`pulley`).
- Extracción de 118 características cinemáticas por ventana de 16 poses 2D de hombro y codo.
- Reentrenamiento de la capa logística sobre características precalculadas para adaptarlo a nuevos ejercicios de brazo con repeticiones etiquetadas.
- Ejecución en CPU sin GPU ni subida de vídeo al servidor.
- Medidas descriptivas adicionales en la demo (abducción, escalada de pared y rotación externa), aunque sin etiquetas de referencia del estudio para esos ejercicios.
- Detección de ciclos de movimiento y cálculo de frecuencia independiente de la velocidad de reproducción.
- Generación de vídeo esqueleto con superposición (`*_overlay.mp4`) y frames anotados para inspección cualitativa.
- Comparación automática entre predicción 2D y referencia angular con marcado de discrepancias en CSV y JSON.
- Inspección por característica nombrada (no es caja negra).
- No dispone de generación de texto, tool calling, capacidades multimodales ni agentes.

## Casos de uso
- **Fisioterapia remota supervisada**: el paciente graba con el móvil el péndulo de Codman o el ejercicio de palo; el modelo corre en CPU en el dispositivo o en el servidor local y devuelve una etiqueta por ventana de 3,2 s, lo que permite generar un informe de adherencia sin visor especializado.
- **Prototipado rápido de un nuevo ejercicio rehabilitador**: con 50–100 repeticiones etiquetadas por el fisioterapeuta, se reentrena la capa logística en la pestaña Train del Playground y se obtiene un clasificador específico con AUC en torno a 0,69–0,80 en personas no vistas.
- **Auditoría de vídeos de estudio LOPO**: en ensayos clínicos pequeños, el modelo permite filtrar automáticamente las ventanas que divergen de la referencia angular (`FAIL`) para priorizar la revisión manual del fisioterapeuta.
- **Investigación en recognition de acciones basada en esqueleto**: las 118 características son reutilizables como *features* en pipelines de clasificación de movimiento de miembro superior, con coste computacional despreciable frente a redes profundas.
- **Monitorización doméstica de adherencia con bajo ancho de banda**: como el modelo consume poses preextraídas (JSON) en lugar de vídeo, el envío de datos desde el domicilio del paciente se reduce a unos pocos kilobytes por sesión.
- **Integración en aplicaciones móviles o de escritorio sin servidor**: el peso de 2.660 bytes y la inferencia en CPU permiten incluirlo en apps de escritorio o móviles sin dependencias de GPU ni modelo de lenguaje.
- **Control de calidad de grabaciones para bases de datos de rehabilitación**: el pipeline compara predicción 2D y referencia angular y marca discrepancias, lo que sirve para detectar vídeos mal encuadrados o con oclusiones antes de incorporarlos a un repositorio de entrenamiento.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el cohorte Shoulder Rehab Cohort (4 pacientes, 8 vídeos únicos, 631 ventanas, validación LOPO). Todos los valores están marcados como no verificados (`verified: false`).

| Métrica | Valor |
|---|---|
| Exactitud balanceada media por pliegue (LOPO) | 72,19 % |
| Exactitud balanceada agregada (LOPO) | 75,8 % |
| Exactitud agregada (LOPO) | 85,1 % |
| Macro-F1 agregado (LOPO) | 0,7318 |

Comprobación adicional declarada por el autor sobre datos públicos para el reentrenamiento: AUC de 0,69 a 0,80 sobre personas no vistas en entrenamiento.

## Requisitos de hardware
- **VRAM estimada**: no aplica; el modelo es una regresión logística de 2.660 bytes que se ejecuta en CPU.
- **GPU recomendadas**: ninguna; cualquier CPU sirve para la inferencia. Las GPU solo aportan valor en la extracción previa de poses con MediaPipe si se procesan vídeos largos.
- **Cabe en cualquier consumidor**: sí, en cualquier CPU, Raspberry Pi incluida, sin requisito de memoria específico.
- **Despliegue**: scripts propios `ml2d.py` (inferencia) y `pipeline.py` (procesado de vídeo extremo a extremo); espacio de Hugging Face (Playground); reentrenamiento con `finetune.py` o desde el navegador.
- **Latencia y throughput**: no se publican cifras; dado el tamaño del modelo, la inferencia por ventana es del orden de microsegundos en CPU, dominada por la extracción de pose (MediaPipe) si se parte de vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RehabMotion-Lite-2D | Regresión logística sobre 118 características cinemáticas | 354 parámetros | 16 poses (3,2 s a 5 Hz) | 72,19 % exactitud balanceada LOPO; 0,7318 macro-F1 | Apache 2.0 con nota `research-only` | Hugging Face, código y demo |
| Alternativas de pose-based action recognition basadas en redes profundas | Transformadores o GCN sobre esqueletos | Millones de parámetros | Varios segundos | No disponible | Habitualmente MIT, Apache 2.0 o CC-BY | Hugging Face y repos académicos |
| Librerías genéricas de análisis biomecánico de ángulos | Reglas y umbrales (no aprendidos) | No aplica | Depende de la implementación | No disponible | Diversas | Repos académicos |
| Modelos genéricos de detección de ejercicio (apps comerciales) | Cajas negras propietarias | No disponible | No disponible | No disponible | Propietaria | SaaS |

No se dispone de benchmarks públicos comparables para ejercicios de rehabilitación de hombro con las mismas etiquetas y el mismo esquema de validación LOPO.

## Limitaciones y advertencias
- **Ámbito muy restringido**: solo los ejercicios de péndulo de Codman y de palo (`pulley`) tienen etiquetas de referencia del estudio. Las medidas descriptivas para abducción, escalada de pared y rotación externa no tienen referencia validada.
- **Cohorte de evaluación mínimo**: 4 pacientes, 8 vídeos únicos y 631 ventanas; la generalización a otras poblaciones, ángulos de cámara o condiciones de iluminación no está establecida.
- **Métricas no verificadas**: todos los resultados del `model-index` figuran como `verified: false`, es decir, autoinformados por el autor.
- **No es una herramienta clínica**: las etiquetas `FAIL`, `NEAR` y `PASS` reflejan acuerdo con una referencia de vídeo y no establecen calidad clínica del ejercicio ni diagnóstico.
- **Dependencia de la pose 2D**: errores en la extracción de pose con MediaPipe (oclusiones, encuadres inadecuados, ropa) se propagan directamente al clasificador; la conversión a H36M no corrige oclusiones.
- **Solo vista 2D**: la proyección a un plano único pierde la componente fronto-posterior del movimiento; la interpretación de ángulos es dependiente del punto de vista de la cámara.
- **Idioma**: el modelo no procesa texto; la documentación y las etiquetas están solo en inglés.
- **Licencia**: la ficha declara Apache 2.0, pero la model card incluye la etiqueta `research-only`; la coexistencia de ambos textos puede generar ambigüedad para despliegues comerciales y conviene aclararla con el autor.
- **Sin cuantizaciones**: el autor no publica variantes GGUF ni cuantizadas (no resultan necesarias por el tamaño del modelo).
- **Sin servicio de inferencia gestionado**: el despliegue exige ejecutar los scripts locales o el Playground; no hay endpoint en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Demo en vivo (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Pestaña de entrenamiento en el Playground: https://quynhphuong1209-rehabmotion-playground.static.hf.space/index.html#train
- Pesos (safetensors): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Guía técnica: `GUIDE.md` en el repositorio del modelo (https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/blob/main/GUIDE.md)
- GIF de demostración: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama del esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Configuración y evaluación: `config.json` en el repositorio del modelo
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
