# PhucDucAnhNguyen/assistant_env_dvgt

## Resumen

`PhucDucAnhNguyen/assistant_env_dvgt` no es un modelo de lenguaje, sino un entorno conda empaquetado para reproducir los experimentos de DVGT y DVGT-2, dos modelos de estimación de trayectoria visual (visual odometry / pose estimation) desarrollados en el repositorio `wzzheng/DVGT`. El paquete, de 4,2 GB comprimido y 7,5 GB descomprimido, congela el código en el commit `51cf3f6`, las dependencias Python y los scripts necesarios para descargar y verificar los pesos de los autores originales.

Su relevancia es de reproducibilidad: permite reconstruir en un solo comando un entorno Linux x86_64 con Python 3.11, PyTorch 2.8.0 y CUDA 12.8, y volver a ejecutar los dos modelos sobre clips de KITTI comparando las poses predichas con las guardadas. No contiene pesos de modelo ni imágenes de dataset; los pesos se descargan desde los enlaces de los autores con verificación SHA-256.

El autor del paquete es PhucDucAnhNguyen, que publica además dos estudios asociados (DVGT y DVGT-2) en su sitio personal. El paquete no es un modelo entrenado, por lo que las filas de arquitectura, parámetros y contexto de la ficha se refieren al entorno y, cuando procede, a los modelos DVGT que contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entorno conda empaquetado (no es un modelo); contiene código de DVGT y DVGT-2 |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | other / mixed-third-party (cada paquete mantiene su propia licencia) |
| Formato de pesos | no incluidos en el repo; se descargan desde enlaces externos con verificación SHA-256 |
| Tamano del repositorio | 4,2 GB comprimido, 7,5 GB descomprimido |
| Plataforma | Linux x86_64, Python 3.11, PyTorch 2.8.0, CUDA 12.8, construido sobre RHEL 9 |
| Modo de ejecucion | solo inferencia |
| Commit del codigo | `51cf3f6` (repositorio `wzzheng/DVGT`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio: empaqueta el entorno de ejecución de DVGT y DVGT-2, dos sistemas de estimación de pose y trayectoria visual publicados por el autor del código original. La arquitectura concreta de DVGT y DVGT-2 no se describe en la model card; la información disponible se limita a que dependen de representaciones visuales tipo DINOv3, ya que la model card indica que el código de DINOv3 de Meta no se incluye y que la misma red se ejecutó a través de Hugging Face `transformers`.

El paquete incluye `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, la carpeta `files/` con scripts propios y la carpeta `data/` con puntuaciones en JSON y poses y trayectorias predichas sobre cuatro clips de KITTI. El script `setup.py` clona el código en el commit estudiado, restaura el entorno, descarga los pesos y datos de demostración de los autores, verifica todos los checksums y coloca los scripts propios. `smoke.sh` descarga los clips de KITTI desde el archivo público, reejecuta los resultados guardados y compara las poses. No se proporcionan detalles de datos de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO, porque el paquete no entrena modelos.

## Capacidades

- Reproducción de inferencia de DVGT y DVGT-2 sobre clips de KITTI.
- Restauración automática de un entorno conda con dependencias fijadas y verificación de integridad mediante SHA-256.
- Descarga automatizada de pesos y datos de demostración desde los enlaces de los autores.
- Ejecución de un smoke test que compara las poses predichas con las guardadas (1.728 arrays de pose verificados como idénticos en L40S).
- Incluye puntuaciones en JSON y poses y trayectorias predichas sobre cuatro clips de KITTI en `data/`.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducir resultados de DVGT y DVGT-2: el paquete permite reconstruir el entorno exacto (commit `51cf3f6`, Python 3.11, PyTorch 2.8.0, CUDA 12.8) y volver a ejecutar los modelos sobre los mismos clips de KITTI para comparar poses frente a las guardadas en `data/`.
- Auditoría de artefactos de investigación: `setup.py` verifica checksums SHA-256 de pesos, datos y código, lo que facilita validar que los artefactos descargados coinciden con los publicados por los autores.
- Punto de partida para experimentos de odometría visual: el entorno ya resuelto evita conflictos de dependencias entre PyTorch, CUDA y librerías auxiliares, permitiendo centrar el trabajo en variaciones del modelo o del pipeline.
- Integración en pipelines de CI para investigación: `smoke.sh` actúa como prueba de regresión que descarga los clips de KITTI y compara las poses predichas, útil para detectar roturas tras cambios en el código o en el entorno.
- Formación y transferencia: el entorno empaquetado con scripts propios en `files/` sirve como base reproducible para que terceros ejecuten los modelos sin reconstruir manualmente el entorno de los autores.
- Análisis de trayectorias en robótica y conducción autónoma: los modelos DVGT y DVGT-2 estiman pose y trayectoria a partir de secuencias visuales, y el paquete proporciona el entorno listo para ejecutarlos sobre datos KITTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación de reproducibilidad: al restaurar el entorno en una carpeta nueva y reejecutar ambos modelos sobre KITTI en una GPU L40S, los 1.728 arrays de pose predichos fueron idénticos a los de las ejecuciones originales.

## Requisitos de hardware

- GPU con soporte CUDA 12.8; el entorno está construido con PyTorch 2.8.0 y CUDA 12.8 sobre RHEL 9.
- La verificación de reproducibilidad se realizó en una NVIDIA L40S; no se especifican requisitos mínimos de VRAM.
- No se indica si los modelos caben en GPU de consumo; no disponible.
- Despliegue: no aplica servidor de inferencia tipo vLLM, llama.cpp, Ollama o TGI; el paquete se ejecuta con scripts Python (`setup.py`, `smoke.sh`, `restore.py`).
- Almacenamiento: 4,2 GB para el paquete comprimido y 7,5 GB descomprimido, más el espacio de los pesos y datos descargados por `setup.py`.
- Restricción de ruta: la ruta completa de la carpeta de destino puede tener como máximo 74 caracteres.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un entorno empaquetado, no un modelo, y no se han proporcionado alternativas comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni imágenes de dataset; los pesos se descargan de enlaces externos durante `setup.py`.
- Solo funciona en Linux x86_64 con Python 3.11, PyTorch 2.8.0 y CUDA 12.8; no hay soporte declarado para macOS, Windows ni otras versiones.
- Solo inferencia: no se incluye código de entrenamiento ni ajuste.
- El código de DINOv3 de Meta no se incluye; se ejecutó la misma red a través de Hugging Face `transformers`.
- La ruta completa de la carpeta de destino no puede superar los 74 caracteres.
- En `data/dvgt1_dec2025` las longitudes están multiplicadas por 10: el script del autor multiplicó cada salida por 10, factor que solo necesitan los pesos más nuevos. Hay que dividir por 10 para interpretar esos resultados.
- Licencia `other` / `mixed-third-party`: cada paquete mantiene su propia licencia y los wheels de PyTorch incluyen bibliotecas CUDA y cuDNN bajo términos de NVIDIA, no bajo licencia open source. Es necesario revisar las licencias de cada componente antes de uso comercial.
- No se especifican sesgos, riesgo de alucinación ni limitaciones de idioma porque no aplica a un entorno de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_dvgt
- Repositorio DVGT: https://github.com/wzzheng/DVGT
- Estudio DVGT: https://phucnda.github.io/assistant/papers/dvgt/
- Estudio DVGT-2: https://phucnda.github.io/assistant/papers/dvgt-2/
